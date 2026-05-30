"""
Tests for the code executor module.

Tests code execution, timeout handling, error handling,
and multi-language support.
"""

import os
import sys
import unittest

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from learnpilot_cli.core.executor import CodeExecutor, ExecutionResult, Language


class TestCodeExecutor(unittest.TestCase):
    """Tests for the CodeExecutor class."""

    def setUp(self):
        """Set up test fixtures."""
        self.executor = CodeExecutor(timeout=5.0)

    def test_python_simple_print(self):
        """Test executing a simple Python print statement."""
        result = self.executor.execute(
            "print('Hello, World!')",
            language=Language.PYTHON,
        )
        self.assertTrue(result.success)
        self.assertEqual(result.stdout.strip(), "Hello, World!")
        self.assertEqual(result.exit_code, 0)

    def test_python_math(self):
        """Test Python math operations."""
        result = self.executor.execute(
            "print(2 + 3 * 4)",
            language=Language.PYTHON,
        )
        self.assertTrue(result.success)
        self.assertEqual(result.stdout.strip(), "14")

    def test_python_variable(self):
        """Test Python variable assignment and usage."""
        result = self.executor.execute(
            "x = 42\nprint(x)",
            language=Language.PYTHON,
        )
        self.assertTrue(result.success)
        self.assertEqual(result.stdout.strip(), "42")

    def test_python_error(self):
        """Test Python runtime error handling."""
        result = self.executor.execute(
            "1 / 0",
            language=Language.PYTHON,
        )
        self.assertFalse(result.success)
        self.assertNotEqual(result.exit_code, 0)
        self.assertIn("ZeroDivisionError", result.stderr)

    def test_python_syntax_error(self):
        """Test Python syntax error handling."""
        result = self.executor.execute(
            "print('unclosed string)",
            language=Language.PYTHON,
        )
        self.assertFalse(result.success)
        self.assertNotEqual(result.exit_code, 0)

    def test_python_stderr(self):
        """Test capturing Python stderr."""
        result = self.executor.execute(
            "import sys\nsys.stderr.write('error message')",
            language=Language.PYTHON,
        )
        self.assertIn("error message", result.stderr)

    def test_python_multiline(self):
        """Test Python multiline code."""
        code = (
            "def greet(name):\n"
            "    return f'Hello, {name}!'\n"
            "print(greet('World'))"
        )
        result = self.executor.execute(code, language=Language.PYTHON)
        self.assertTrue(result.success)
        self.assertEqual(result.stdout.strip(), "Hello, World!")

    def test_timeout(self):
        """Test execution timeout."""
        executor = CodeExecutor(timeout=1.0)
        result = executor.execute(
            "import time\ntime.sleep(10)",
            language=Language.PYTHON,
        )
        self.assertFalse(result.success)
        self.assertTrue(result.timed_out)

    def test_execution_time_recorded(self):
        """Test that execution time is recorded."""
        result = self.executor.execute(
            "print('test')",
            language=Language.PYTHON,
        )
        self.assertGreater(result.execution_time, 0.0)

    def test_empty_code(self):
        """Test executing empty code."""
        result = self.executor.execute("", language=Language.PYTHON)
        self.assertTrue(result.success)

    def test_python_imports(self):
        """Test Python with imports."""
        result = self.executor.execute(
            "import json\nprint(json.dumps({'a': 1}))",
            language=Language.PYTHON,
        )
        self.assertTrue(result.success)
        self.assertIn('"a"', result.stdout)

    def test_python_list_comprehension(self):
        """Test Python list comprehension."""
        result = self.executor.execute(
            "print([x**2 for x in range(5)])",
            language=Language.PYTHON,
        )
        self.assertTrue(result.success)
        self.assertEqual(result.stdout.strip(), "[0, 1, 4, 9, 16]")

    def test_result_str_representation(self):
        """Test ExecutionResult string representation."""
        result = ExecutionResult(
            success=True,
            stdout="hello",
            stderr="",
            exit_code=0,
            execution_time=0.1,
            language="python",
        )
        result_str = str(result)
        self.assertIn("OK", result_str)
        self.assertIn("hello", result_str)

    def test_result_str_failure(self):
        """Test ExecutionResult string for failure."""
        result = ExecutionResult(
            success=False,
            stdout="",
            stderr="error",
            exit_code=1,
            execution_time=0.1,
            language="python",
        )
        result_str = str(result)
        self.assertIn("FAIL", result_str)

    def test_max_output_truncation(self):
        """Test that output is truncated when too large."""
        executor = CodeExecutor(max_output_size=100)
        large_output = "x" * 200
        result = executor.execute(
            f"print('{large_output}')",
            language=Language.PYTHON,
        )
        self.assertIn("truncated", result.stdout)

    def test_is_available_python(self):
        """Test Python availability check."""
        self.assertTrue(CodeExecutor.is_available(Language.PYTHON))

    def test_is_available_javascript(self):
        """Test JavaScript availability check (may or may not be available)."""
        # Just ensure it doesn't crash
        result = CodeExecutor.is_available(Language.JAVASCRIPT)
        self.assertIsInstance(result, bool)

    def test_is_available_sql(self):
        """Test SQL availability check (may or may not be available)."""
        result = CodeExecutor.is_available(Language.SQL)
        self.assertIsInstance(result, bool)

    def test_is_available_go(self):
        """Test Go availability check (may or may not be available)."""
        result = CodeExecutor.is_available(Language.GO)
        self.assertIsInstance(result, bool)


class TestJavaScriptExecution(unittest.TestCase):
    """Tests for JavaScript code execution."""

    def setUp(self):
        """Set up test fixtures."""
        self.executor = CodeExecutor(timeout=5.0)

    def test_javascript_simple(self):
        """Test simple JavaScript execution if Node.js is available."""
        if not CodeExecutor.is_available(Language.JAVASCRIPT):
            self.skipTest("Node.js not available")

        result = self.executor.execute(
            "console.log('Hello from JS')",
            language=Language.JAVASCRIPT,
        )
        self.assertTrue(result.success)
        self.assertIn("Hello from JS", result.stdout)

    def test_javascript_math(self):
        """Test JavaScript math operations if Node.js is available."""
        if not CodeExecutor.is_available(Language.JAVASCRIPT):
            self.skipTest("Node.js not available")

        result = self.executor.execute(
            "console.log(2 + 3)",
            language=Language.JAVASCRIPT,
        )
        self.assertTrue(result.success)
        self.assertIn("5", result.stdout)


class TestSQLExecution(unittest.TestCase):
    """Tests for SQL code execution."""

    def setUp(self):
        """Set up test fixtures."""
        self.executor = CodeExecutor(timeout=5.0)

    def test_sql_simple(self):
        """Test simple SQL execution if sqlite3 is available."""
        if not CodeExecutor.is_available(Language.SQL):
            self.skipTest("sqlite3 not available")

        result = self.executor.execute(
            "SELECT 1 + 1;",
            language=Language.SQL,
        )
        self.assertTrue(result.success)
        self.assertIn("2", result.stdout)


if __name__ == "__main__":
    unittest.main()
