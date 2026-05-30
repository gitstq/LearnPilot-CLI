"""
Exercise validator for LearnPilot.

Supports multiple validation strategies:
- Output matching (exact or partial)
- Regular expression matching
- Custom assertion expressions
- Multi-test case support
"""

import re
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Optional


class _TestType(Enum):
    """Types of test validation."""
    OUTPUT_MATCH = "output_match"
    OUTPUT_CONTAINS = "output_contains"
    REGEX_MATCH = "regex_match"
    ASSERT = "assert"
    EXIT_CODE = "exit_code"
    NO_ERROR = "no_error"


# Public alias to avoid pytest collection warnings
TestType = _TestType


@dataclass
class TestCase:
    """A single test case for validating code output."""
    type: TestType
    expected: Any = None
    expression: str = ""
    description: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> "TestCase":
        """Create a TestCase from a dictionary."""
        test_type = TestType(data.get("type", "output_match"))
        return cls(
            type=test_type,
            expected=data.get("expected"),
            expression=data.get("expression", ""),
            description=data.get("description", ""),
        )

    def __str__(self) -> str:
        if self.description:
            return self.description
        if self.type == TestType.OUTPUT_MATCH:
            return f"Output matches: {self.expected!r}"
        if self.type == TestType.OUTPUT_CONTAINS:
            return f"Output contains: {self.expected!r}"
        if self.type == TestType.REGEX_MATCH:
            return f"Output matches regex: {self.expression}"
        if self.type == TestType.ASSERT:
            return f"Assertion: {self.expression}"
        if self.type == TestType.EXIT_CODE:
            return f"Exit code is: {self.expected}"
        if self.type == TestType.NO_ERROR:
            return "No errors in stderr"
        return f"Test({self.type.value})"


@dataclass
class ValidationResult:
    """Result of validating a single test case."""
    passed: bool
    test: TestCase
    actual: str = ""
    message: str = ""
    hint: str = ""

    def __str__(self) -> str:
        status = "PASS" if self.passed else "FAIL"
        msg = f"[{status}] {self.test}"
        if not self.passed and self.actual:
            msg += f"\n  Got: {self.actual!r}"
        if not self.passed and self.message:
            msg += f"\n  {self.message}"
        return msg


class Validator:
    """
    Exercise validator that checks code output against expected results.

    Supports multiple validation strategies and provides detailed feedback.
    """

    def __init__(self) -> None:
        """Initialize the validator."""
        self._assert_globals: dict[str, Any] = {
            "abs": abs,
            "all": all,
            "any": any,
            "bool": bool,
            "dict": dict,
            "enumerate": enumerate,
            "filter": filter,
            "float": float,
            "int": int,
            "isinstance": isinstance,
            "len": len,
            "list": list,
            "map": map,
            "max": max,
            "min": min,
            "print": lambda *a: None,
            "range": range,
            "re": re,
            "round": round,
            "set": set,
            "sorted": sorted,
            "str": str,
            "sum": sum,
            "tuple": tuple,
            "zip": zip,
        }

    def validate(
        self,
        stdout: str,
        stderr: str,
        exit_code: int,
        tests: list[dict],
    ) -> list[ValidationResult]:
        """
        Validate code output against a list of test cases.

        Args:
            stdout: The standard output from code execution.
            stderr: The standard error from code execution.
            exit_code: The exit code from code execution.
            tests: List of test case dictionaries.

        Returns:
            List of ValidationResult objects.
        """
        results: list[ValidationResult] = []

        for test_data in tests:
            test = TestCase.from_dict(test_data)
            result = self._run_test(test, stdout, stderr, exit_code)
            results.append(result)

        return results

    def _run_test(
        self,
        test: TestCase,
        stdout: str,
        stderr: str,
        exit_code: int,
    ) -> ValidationResult:
        """Run a single test case and return the result."""
        if test.type == TestType.OUTPUT_MATCH:
            return self._test_output_match(test, stdout)
        if test.type == TestType.OUTPUT_CONTAINS:
            return self._test_output_contains(test, stdout)
        if test.type == TestType.REGEX_MATCH:
            return self._test_regex_match(test, stdout)
        if test.type == TestType.ASSERT:
            return self._test_assert(test, stdout, stderr)
        if test.type == TestType.EXIT_CODE:
            return self._test_exit_code(test, exit_code)
        if test.type == TestType.NO_ERROR:
            return self._test_no_error(test, stderr)

        return ValidationResult(
            passed=False,
            test=test,
            message=f"Unknown test type: {test.type}",
        )

    def _test_output_match(self, test: TestCase, stdout: str) -> ValidationResult:
        """Test that stdout exactly matches the expected output."""
        expected = str(test.expected) if test.expected is not None else ""
        actual = stdout.strip()
        passed = actual == expected.strip()

        return ValidationResult(
            passed=passed,
            test=test,
            actual=actual,
            message="" if passed else f"Expected {expected!r}, got {actual!r}",
        )

    def _test_output_contains(self, test: TestCase, stdout: str) -> ValidationResult:
        """Test that stdout contains the expected substring."""
        expected = str(test.expected) if test.expected is not None else ""
        actual = stdout
        passed = expected in actual

        return ValidationResult(
            passed=passed,
            test=test,
            actual=actual,
            message="" if passed else f"Output does not contain {expected!r}",
        )

    def _test_regex_match(self, test: TestCase, stdout: str) -> ValidationResult:
        """Test that stdout matches the given regular expression."""
        pattern = test.expression or str(test.expected or "")
        actual = stdout

        try:
            match = re.search(pattern, actual, re.MULTILINE | re.DOTALL)
            passed = match is not None
        except re.error as exc:
            return ValidationResult(
                passed=False,
                test=test,
                actual=actual,
                message=f"Invalid regex pattern: {exc}",
            )

        return ValidationResult(
            passed=passed,
            test=test,
            actual=actual,
            message="" if passed else f"Output does not match pattern: {pattern}",
        )

    def _test_assert(self, test: TestCase, stdout: str, stderr: str) -> ValidationResult:
        """
        Test a custom assertion expression.

        The expression can reference 'output' (stdout), 'error' (stderr),
        and common Python built-in functions.
        """
        expression = test.expression
        if not expression:
            return ValidationResult(
                passed=False,
                test=test,
                message="No assertion expression provided",
            )

        # Build safe evaluation namespace
        namespace = dict(self._assert_globals)
        namespace["output"] = stdout
        namespace["error"] = stderr
        namespace["stdout"] = stdout
        namespace["stderr"] = stderr

        # Parse stdout lines into a variable if output looks like assignments
        lines = stdout.strip().split("\n")
        namespace["lines"] = lines
        namespace["first_line"] = lines[0] if lines else ""

        try:
            result = eval(expression, {"__builtins__": {}}, namespace)  # noqa: S307
            passed = bool(result)
        except Exception as exc:
            return ValidationResult(
                passed=False,
                test=test,
                actual=stdout,
                message=f"Assertion error: {exc}",
            )

        return ValidationResult(
            passed=passed,
            test=test,
            actual=stdout,
            message="" if passed else f"Assertion failed: {expression}",
        )

    def _test_exit_code(self, test: TestCase, exit_code: int) -> ValidationResult:
        """Test that the exit code matches the expected value."""
        expected = int(test.expected) if test.expected is not None else 0
        passed = exit_code == expected

        return ValidationResult(
            passed=passed,
            test=test,
            actual=str(exit_code),
            message="" if passed else f"Expected exit code {expected}, got {exit_code}",
        )

    def _test_no_error(self, test: TestCase, stderr: str) -> ValidationResult:
        """Test that there is no output on stderr."""
        passed = stderr.strip() == ""

        return ValidationResult(
            passed=passed,
            test=test,
            actual=stderr,
            message="" if passed else f"Unexpected error output: {stderr.strip()[:200]}",
        )

    def validate_all_passed(self, results: list[ValidationResult]) -> bool:
        """Check if all validation results passed."""
        return all(r.passed for r in results)

    def get_summary(self, results: list[ValidationResult]) -> str:
        """Get a summary string of validation results."""
        total = len(results)
        passed = sum(1 for r in results if r.passed)
        failed = total - passed

        if failed == 0:
            return f"All {total} tests passed!"
        return f"{passed}/{total} tests passed, {failed} failed"
