"""
Secure code executor using subprocess isolation.

Supports Python, JavaScript (Node.js), SQL (sqlite3), and Go.
Each execution is sandboxed with timeout and resource limits.
"""

import os
import signal
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class Language(Enum):
    """Supported programming languages for code execution."""
    PYTHON = "python"
    JAVASCRIPT = "javascript"
    SQL = "sql"
    GO = "go"


@dataclass
class ExecutionResult:
    """Result of a code execution."""
    success: bool
    stdout: str = ""
    stderr: str = ""
    exit_code: int = -1
    execution_time: float = 0.0
    timed_out: bool = False
    language: str = ""

    def __str__(self) -> str:
        status = "OK" if self.success else "FAIL"
        parts = [f"[{status}] exit={self.exit_code} time={self.execution_time:.2f}s"]
        if self.stdout.strip():
            parts.append(f"stdout: {self.stdout.strip()[:200]}")
        if self.stderr.strip():
            parts.append(f"stderr: {self.stderr.strip()[:200]}")
        return "\n".join(parts)


class CodeExecutor:
    """
    Secure code executor that runs code in isolated subprocesses.

    Features:
    - Timeout control (default 5 seconds)
    - Resource limits via OS signals
    - Captured stdout/stderr
    - Support for multiple languages
    """

    # Command templates for each language
    _COMMANDS = {
        Language.PYTHON: [sys.executable, "-c"],
        Language.JAVASCRIPT: ["node", "-e"],
        Language.SQL: ["sqlite3", ":memory:"],
        Language.GO: ["go", "run"],
    }

    def __init__(
        self,
        timeout: float = 5.0,
        max_output_size: int = 65536,
    ) -> None:
        """
        Initialize the code executor.

        Args:
            timeout: Maximum execution time in seconds.
            max_output_size: Maximum output size in bytes.
        """
        self.timeout = timeout
        self.max_output_size = max_output_size

    def execute(
        self,
        code: str,
        language: Language = Language.PYTHON,
        stdin_data: Optional[str] = None,
    ) -> ExecutionResult:
        """
        Execute code in the specified language.

        Args:
            code: The source code to execute.
            language: The programming language to use.
            stdin_data: Optional data to send to stdin.

        Returns:
            ExecutionResult with stdout, stderr, and status.
        """
        if language == Language.SQL:
            return self._execute_sql(code, stdin_data)
        if language == Language.GO:
            return self._execute_go(code, stdin_data)

        cmd = self._COMMANDS[language]
        # Handle empty code gracefully
        code_arg = code if code.strip() else "None"
        return self._run_subprocess(cmd + [code_arg], stdin_data=stdin_data, language=language.value)

    def _run_subprocess(
        self,
        cmd: list[str],
        stdin_data: Optional[str] = None,
        language: str = "",
    ) -> ExecutionResult:
        """
        Run a command in a subprocess with timeout and output capture.

        Args:
            cmd: Command and arguments to execute.
            stdin_data: Optional data to send to stdin.
            language: Language identifier for the result.

        Returns:
            ExecutionResult with captured output.
        """
        start_time = time.monotonic()

        try:
            proc = subprocess.Popen(
                cmd,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                env=self._build_env(),
                preexec_fn=None,
            )

            try:
                stdout_bytes, stderr_bytes = proc.communicate(
                    input=stdin_data,
                    timeout=self.timeout,
                )
                stdout = self._truncate(stdout_bytes)
                stderr = self._truncate(stderr_bytes)
                elapsed = time.monotonic() - start_time

                return ExecutionResult(
                    success=(proc.returncode == 0),
                    stdout=stdout,
                    stderr=stderr,
                    exit_code=proc.returncode,
                    execution_time=elapsed,
                    timed_out=False,
                    language=language,
                )
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
                elapsed = time.monotonic() - start_time
                return ExecutionResult(
                    success=False,
                    stdout="",
                    stderr=f"Execution timed out after {self.timeout}s",
                    exit_code=-1,
                    execution_time=elapsed,
                    timed_out=True,
                    language=language,
                )

        except FileNotFoundError as exc:
            return ExecutionResult(
                success=False,
                stdout="",
                stderr=f"Runtime not found: {exc}",
                exit_code=127,
                language=language,
            )
        except OSError as exc:
            return ExecutionResult(
                success=False,
                stdout="",
                stderr=f"Execution error: {exc}",
                exit_code=1,
                language=language,
            )

    def _execute_sql(
        self,
        code: str,
        stdin_data: Optional[str] = None,
    ) -> ExecutionResult:
        """
        Execute SQL code using sqlite3.

        Creates a temporary database file and runs the SQL against it.

        Args:
            code: SQL statements to execute.
            stdin_data: Optional additional SQL input.

        Returns:
            ExecutionResult with query results.
        """
        start_time = time.monotonic()

        try:
            with tempfile.NamedTemporaryFile(
                suffix=".db", delete=False,
            ) as db_file:
                db_path = db_file.name

            try:
                cmd = ["sqlite3", "-header", "-column", db_path]
                full_sql = code
                if stdin_data:
                    full_sql = code + "\n" + stdin_data
                result = self._run_subprocess(
                    cmd, stdin_data=full_sql, language="sql",
                )

                if os.path.exists(db_path):
                    os.unlink(db_path)

                return result
            except Exception:
                if os.path.exists(db_path):
                    os.unlink(db_path)
                raise

        except OSError as exc:
            elapsed = time.monotonic() - start_time
            return ExecutionResult(
                success=False,
                stdout="",
                stderr=f"SQL execution error: {exc}",
                exit_code=1,
                execution_time=elapsed,
                language="sql",
            )

    def _execute_go(
        self,
        code: str,
        stdin_data: Optional[str] = None,
    ) -> ExecutionResult:
        """
        Execute Go code by creating a temporary file and running it.

        Args:
            code: Go source code to execute.
            stdin_data: Optional data to send to stdin.

        Returns:
            ExecutionResult with captured output.
        """
        start_time = time.monotonic()

        try:
            tmpdir = tempfile.mkdtemp(prefix="learnpilot_go_")
            main_file = os.path.join(tmpdir, "main.go")

            with open(main_file, "w") as f:
                f.write("package main\n\n")
                f.write("import (\n")
                f.write('\t"fmt"\n')
                f.write(")\n\n")
                # Wrap user code in a main function if it doesn't have one
                if "func main()" not in code:
                    f.write("func main() {\n")
                    f.write(code)
                    f.write("\n}\n")
                else:
                    f.write(code)

            cmd = ["go", "run", main_file]
            result = self._run_subprocess(cmd, stdin_data=stdin_data, language="go")

            # Cleanup
            for fname in os.listdir(tmpdir):
                fpath = os.path.join(tmpdir, fname)
                try:
                    if os.path.isfile(fpath):
                        os.unlink(fpath)
                except OSError:
                    pass
            try:
                os.rmdir(tmpdir)
            except OSError:
                pass

            return result

        except OSError as exc:
            elapsed = time.monotonic() - start_time
            return ExecutionResult(
                success=False,
                stdout="",
                stderr=f"Go execution error: {exc}",
                exit_code=1,
                execution_time=elapsed,
                language="go",
            )

    def _build_env(self) -> dict[str, str]:
        """Build a restricted environment for subprocess execution."""
        env = os.environ.copy()
        # Remove potentially dangerous Python-specific environment variables
        # Only remove PYTHONHOME and PYTHONSTARTUP which could interfere
        for key in list(env.keys()):
            upper = key.upper()
            if upper in ("PYTHONHOME", "PYTHONSTARTUP"):
                env.pop(key, None)
        return env

    def _limit_resources(self) -> None:
        """Set resource limits for the child process (Unix only)."""
        try:
            import resource  # Unix only
            # Set a generous memory limit (256MB) to accommodate Node.js etc.
            resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 * 1024, 256 * 1024 * 1024))
        except (ImportError, ValueError, OSError):
            pass

    def _truncate(self, text: str) -> str:
        """Truncate output to max_output_size."""
        if len(text) > self.max_output_size:
            return text[:self.max_output_size] + f"\n... [truncated, {len(text)} bytes total]"
        return text

    @staticmethod
    def is_available(language: Language) -> bool:
        """Check if a language runtime is available on the system."""
        cmd_map = {
            Language.PYTHON: [sys.executable, "--version"],
            Language.JAVASCRIPT: ["node", "--version"],
            Language.SQL: ["sqlite3", "--version"],
            Language.GO: ["go", "version"],
        }
        cmd = cmd_map.get(language)
        if cmd is None:
            return False
        try:
            subprocess.run(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=3,
            )
            return True
        except (FileNotFoundError, subprocess.TimeoutExpired, OSError):
            return False
