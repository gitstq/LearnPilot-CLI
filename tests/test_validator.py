"""
Tests for the validator module.

Tests output matching, regex matching, assertion validation,
and multi-test case support.
"""

import os
import sys
import unittest

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from learnpilot_cli.core.validator import (
    TestType,
    TestCase,
    ValidationResult,
    Validator,
)


class TestTestCase(unittest.TestCase):
    """Tests for the TestCase dataclass."""

    def test_from_dict_output_match(self):
        """Test creating a TestCase from a dictionary."""
        data = {
            "type": "output_match",
            "expected": "hello",
            "description": "Should output hello",
        }
        test = TestCase.from_dict(data)
        self.assertEqual(test.type, TestType.OUTPUT_MATCH)
        self.assertEqual(test.expected, "hello")
        self.assertEqual(test.description, "Should output hello")

    def test_from_dict_assert(self):
        """Test creating an assertion TestCase."""
        data = {
            "type": "assert",
            "expression": "len(output) > 0",
        }
        test = TestCase.from_dict(data)
        self.assertEqual(test.type, TestType.ASSERT)
        self.assertEqual(test.expression, "len(output) > 0")

    def test_from_dict_default_type(self):
        """Test default test type when not specified."""
        data = {"expected": "test"}
        test = TestCase.from_dict(data)
        self.assertEqual(test.type, TestType.OUTPUT_MATCH)

    def test_str_representation(self):
        """Test string representation of TestCase."""
        test = TestCase(
            type=TestType.OUTPUT_MATCH,
            expected="hello",
            description="Test output",
        )
        self.assertEqual(str(test), "Test output")

    def test_str_representation_no_description(self):
        """Test string representation without description."""
        test = TestCase(
            type=TestType.OUTPUT_MATCH,
            expected="hello",
        )
        self.assertIn("hello", str(test))


class TestOutputMatchValidation(unittest.TestCase):
    """Tests for output match validation."""

    def setUp(self):
        """Set up test fixtures."""
        self.validator = Validator()

    def test_exact_match_pass(self):
        """Test exact output match passes."""
        results = self.validator.validate(
            stdout="hello\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "output_match", "expected": "hello"}],
        )
        self.assertTrue(results[0].passed)

    def test_exact_match_fail(self):
        """Test exact output match fails on mismatch."""
        results = self.validator.validate(
            stdout="goodbye\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "output_match", "expected": "hello"}],
        )
        self.assertFalse(results[0].passed)
        self.assertIn("Expected", results[0].message)

    def test_exact_match_with_whitespace(self):
        """Test that whitespace is trimmed for comparison."""
        results = self.validator.validate(
            stdout="  hello  \n",
            stderr="",
            exit_code=0,
            tests=[{"type": "output_match", "expected": "hello"}],
        )
        self.assertTrue(results[0].passed)


class TestOutputContainsValidation(unittest.TestCase):
    """Tests for output contains validation."""

    def setUp(self):
        """Set up test fixtures."""
        self.validator = Validator()

    def test_contains_pass(self):
        """Test output contains passes when substring is found."""
        results = self.validator.validate(
            stdout="hello world\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "output_contains", "expected": "world"}],
        )
        self.assertTrue(results[0].passed)

    def test_contains_fail(self):
        """Test output contains fails when substring is not found."""
        results = self.validator.validate(
            stdout="hello world\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "output_contains", "expected": "foo"}],
        )
        self.assertFalse(results[0].passed)

    def test_empty_expected(self):
        """Test output contains with empty expected string."""
        results = self.validator.validate(
            stdout="hello\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "output_contains", "expected": ""}],
        )
        self.assertTrue(results[0].passed)


class TestRegexValidation(unittest.TestCase):
    """Tests for regex match validation."""

    def setUp(self):
        """Set up test fixtures."""
        self.validator = Validator()

    def test_regex_match_pass(self):
        """Test regex match passes when pattern matches."""
        results = self.validator.validate(
            stdout="Age: 25\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "regex_match", "expression": r"Age: \d+"}],
        )
        self.assertTrue(results[0].passed)

    def test_regex_match_fail(self):
        """Test regex match fails when pattern doesn't match."""
        results = self.validator.validate(
            stdout="Age: unknown\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "regex_match", "expression": r"Age: \d+"}],
        )
        self.assertFalse(results[0].passed)

    def test_regex_multiline(self):
        """Test regex matching across multiple lines."""
        results = self.validator.validate(
            stdout="line1\nline2\nline3\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "regex_match", "expression": r"line2"}],
        )
        self.assertTrue(results[0].passed)

    def test_invalid_regex(self):
        """Test handling of invalid regex pattern."""
        results = self.validator.validate(
            stdout="test\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "regex_match", "expression": "[invalid"}],
        )
        self.assertFalse(results[0].passed)
        self.assertIn("Invalid regex", results[0].message)


class TestAssertValidation(unittest.TestCase):
    """Tests for assertion validation."""

    def setUp(self):
        """Set up test fixtures."""
        self.validator = Validator()

    def test_assert_output_length(self):
        """Test assertion on output length."""
        results = self.validator.validate(
            stdout="hello\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "assert", "expression": "len(output) > 0"}],
        )
        self.assertTrue(results[0].passed)

    def test_assert_output_empty(self):
        """Test assertion that output is empty."""
        results = self.validator.validate(
            stdout="",
            stderr="",
            exit_code=0,
            tests=[{"type": "assert", "expression": "output == ''"}],
        )
        self.assertTrue(results[0].passed)

    def test_assert_fail(self):
        """Test assertion failure."""
        results = self.validator.validate(
            stdout="hello\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "assert", "expression": "output == ''"}],
        )
        self.assertFalse(results[0].passed)

    def test_assert_with_lines(self):
        """Test assertion using lines variable."""
        results = self.validator.validate(
            stdout="line1\nline2\nline3\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "assert", "expression": "len(lines) == 3"}],
        )
        self.assertTrue(results[0].passed)

    def test_assert_with_first_line(self):
        """Test assertion using first_line variable."""
        results = self.validator.validate(
            stdout="hello world\nfoo bar\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "assert", "expression": "'hello' in first_line"}],
        )
        self.assertTrue(results[0].passed)

    def test_assert_no_expression(self):
        """Test assertion with no expression returns failure."""
        results = self.validator.validate(
            stdout="test\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "assert"}],
        )
        self.assertFalse(results[0].passed)

    def test_assert_error_output(self):
        """Test assertion using error variable."""
        results = self.validator.validate(
            stdout="",
            stderr="Error: something went wrong",
            exit_code=1,
            tests=[{"type": "assert", "expression": "'Error' in error"}],
        )
        self.assertTrue(results[0].passed)


class TestExitCodeValidation(unittest.TestCase):
    """Tests for exit code validation."""

    def setUp(self):
        """Set up test fixtures."""
        self.validator = Validator()

    def test_exit_code_zero(self):
        """Test exit code 0 check."""
        results = self.validator.validate(
            stdout="",
            stderr="",
            exit_code=0,
            tests=[{"type": "exit_code", "expected": 0}],
        )
        self.assertTrue(results[0].passed)

    def test_exit_code_nonzero(self):
        """Test non-zero exit code check."""
        results = self.validator.validate(
            stdout="",
            stderr="",
            exit_code=1,
            tests=[{"type": "exit_code", "expected": 1}],
        )
        self.assertTrue(results[0].passed)

    def test_exit_code_mismatch(self):
        """Test exit code mismatch."""
        results = self.validator.validate(
            stdout="",
            stderr="",
            exit_code=0,
            tests=[{"type": "exit_code", "expected": 1}],
        )
        self.assertFalse(results[0].passed)


class TestNoErrorValidation(unittest.TestCase):
    """Tests for no-error validation."""

    def setUp(self):
        """Set up test fixtures."""
        self.validator = Validator()

    def test_no_error_pass(self):
        """Test no error passes when stderr is empty."""
        results = self.validator.validate(
            stdout="output\n",
            stderr="",
            exit_code=0,
            tests=[{"type": "no_error"}],
        )
        self.assertTrue(results[0].passed)

    def test_no_error_fail(self):
        """Test no error fails when stderr has content."""
        results = self.validator.validate(
            stdout="output\n",
            stderr="Error occurred",
            exit_code=1,
            tests=[{"type": "no_error"}],
        )
        self.assertFalse(results[0].passed)


class TestMultiTestCase(unittest.TestCase):
    """Tests for multiple test cases."""

    def setUp(self):
        """Set up test fixtures."""
        self.validator = Validator()

    def test_all_passed(self):
        """Test all_passed with all passing tests."""
        results = [
            ValidationResult(passed=True, test=TestCase(type=TestType.NO_ERROR)),
            ValidationResult(passed=True, test=TestCase(type=TestType.NO_ERROR)),
        ]
        self.assertTrue(self.validator.validate_all_passed(results))

    def test_not_all_passed(self):
        """Test all_passed with some failing tests."""
        results = [
            ValidationResult(passed=True, test=TestCase(type=TestType.NO_ERROR)),
            ValidationResult(passed=False, test=TestCase(type=TestType.NO_ERROR)),
        ]
        self.assertFalse(self.validator.validate_all_passed(results))

    def test_empty_results(self):
        """Test all_passed with empty results."""
        self.assertTrue(self.validator.validate_all_passed([]))

    def test_get_summary_all_passed(self):
        """Test summary with all tests passing."""
        results = [
            ValidationResult(passed=True, test=TestCase(type=TestType.NO_ERROR)),
            ValidationResult(passed=True, test=TestCase(type=TestType.NO_ERROR)),
            ValidationResult(passed=True, test=TestCase(type=TestType.NO_ERROR)),
        ]
        summary = self.validator.get_summary(results)
        self.assertIn("3 tests passed", summary)

    def test_get_summary_with_failures(self):
        """Test summary with some failures."""
        results = [
            ValidationResult(passed=True, test=TestCase(type=TestType.NO_ERROR)),
            ValidationResult(passed=False, test=TestCase(type=TestType.NO_ERROR)),
        ]
        summary = self.validator.get_summary(results)
        self.assertIn("1/2", summary)
        self.assertIn("1 failed", summary)

    def test_multiple_tests_validation(self):
        """Test validating multiple test cases at once."""
        tests = [
            {"type": "output_match", "expected": "hello"},
            {"type": "no_error"},
            {"type": "exit_code", "expected": 0},
        ]
        results = self.validator.validate(
            stdout="hello\n",
            stderr="",
            exit_code=0,
            tests=tests,
        )
        self.assertEqual(len(results), 3)
        self.assertTrue(all(r.passed for r in results))

    def test_mixed_results(self):
        """Test validation with mixed pass/fail results."""
        tests = [
            {"type": "output_match", "expected": "hello"},
            {"type": "output_match", "expected": "world"},
        ]
        results = self.validator.validate(
            stdout="hello\n",
            stderr="",
            exit_code=0,
            tests=tests,
        )
        self.assertEqual(len(results), 2)
        self.assertTrue(results[0].passed)
        self.assertFalse(results[1].passed)


class TestValidationResult(unittest.TestCase):
    """Tests for ValidationResult."""

    def test_str_passed(self):
        """Test string representation of passed result."""
        test = TestCase(type=TestType.NO_ERROR)
        result = ValidationResult(passed=True, test=test)
        self.assertIn("PASS", str(result))

    def test_str_failed(self):
        """Test string representation of failed result."""
        test = TestCase(type=TestType.NO_ERROR)
        result = ValidationResult(
            passed=False,
            test=test,
            actual="error output",
            message="Something went wrong",
        )
        result_str = str(result)
        self.assertIn("FAIL", result_str)
        self.assertIn("error output", result_str)
        self.assertIn("Something went wrong", result_str)


if __name__ == "__main__":
    unittest.main()
