"""
Tests for the learning engine module.

Tests course loading, exercise state management, and engine operations.
"""

import json
import os
import sys
import tempfile
import unittest
from unittest.mock import MagicMock, patch

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from learnpilot_cli.core.engine import LearningEngine
from learnpilot_cli.core.progress import ExerciseStatus, ProgressTracker
from learnpilot_cli.courses.registry import CourseRegistry
from learnpilot_cli.utils.config import ConfigManager
from learnpilot_cli.utils.i18n import I18n


class TestCourseRegistry(unittest.TestCase):
    """Tests for the CourseRegistry class."""

    def setUp(self):
        """Set up test fixtures."""
        self.registry = CourseRegistry()

    def test_builtin_courses_registered(self):
        """Test that built-in courses are registered on init."""
        courses = self.registry.get_all_courses()
        self.assertGreaterEqual(len(courses), 4)

    def test_get_course_by_id(self):
        """Test retrieving a course by its ID."""
        course = self.registry.get_course("python-basics")
        self.assertIsNotNone(course)
        self.assertEqual(course["id"], "python-basics")
        self.assertEqual(course["language"], "python")

    def test_get_nonexistent_course(self):
        """Test that nonexistent course returns None."""
        course = self.registry.get_course("nonexistent")
        self.assertIsNone(course)

    def test_course_exists(self):
        """Test course existence check."""
        self.assertTrue(self.registry.course_exists("python-basics"))
        self.assertFalse(self.registry.course_exists("nonexistent"))

    def test_get_courses_by_language(self):
        """Test filtering courses by language."""
        python_courses = self.registry.get_courses_by_language("python")
        self.assertGreater(len(python_courses), 0)
        for c in python_courses:
            self.assertEqual(c["language"], "python")

    def test_get_all_lessons(self):
        """Test getting all lessons across courses."""
        lessons = self.registry.get_all_lessons()
        self.assertGreater(len(lessons), 0)

    def test_get_lessons_by_language(self):
        """Test filtering lessons by language."""
        js_lessons = self.registry.get_all_lessons(language="javascript")
        self.assertGreater(len(js_lessons), 0)
        for item in js_lessons:
            self.assertEqual(item["course"]["language"], "javascript")

    def test_get_total_lesson_count(self):
        """Test total lesson count."""
        total = self.registry.get_total_lesson_count()
        self.assertGreater(total, 0)

    def test_register_custom_course(self):
        """Test registering a custom course."""
        custom_course = {
            "id": "test-course",
            "title": "Test Course",
            "language": "python",
            "difficulty": "beginner",
            "chapters": [
                {
                    "id": "ch1",
                    "title": "Chapter 1",
                    "lessons": [
                        {
                            "id": "l1",
                            "title": "Lesson 1",
                            "description": "Test lesson",
                            "starter_code": "",
                            "tests": [],
                            "hints": [],
                            "solution": "",
                        }
                    ],
                }
            ],
        }
        self.registry.register(custom_course)
        self.assertTrue(self.registry.course_exists("test-course"))

        # Test unregister
        result = self.registry.unregister("test-course")
        self.assertTrue(result)
        self.assertFalse(self.registry.course_exists("test-course"))

    def test_register_invalid_course(self):
        """Test that registering an invalid course raises ValueError."""
        with self.assertRaises(ValueError):
            self.registry.register({"title": "No ID"})

        with self.assertRaises(ValueError):
            self.registry.register({"id": "no-fields"})


class TestProgressTracker(unittest.TestCase):
    """Tests for the ProgressTracker class."""

    def setUp(self):
        """Set up test fixtures with a temporary file."""
        self.tmpfile = tempfile.NamedTemporaryFile(
            delete=False, suffix=".json",
        )
        self.tmpfile.close()
        self.tracker = ProgressTracker(storage_path=self.tmpfile.name)

    def tearDown(self):
        """Clean up temporary files."""
        if os.path.exists(self.tmpfile.name):
            os.unlink(self.tmpfile.name)

    def test_initial_state(self):
        """Test that tracker starts with empty state."""
        progress = self.tracker.get_all_progress()
        self.assertEqual(len(progress), 0)

    def test_start_exercise(self):
        """Test starting an exercise."""
        ep = self.tracker.start_exercise("python-basics", "var-1")
        self.assertEqual(ep.status, ExerciseStatus.IN_PROGRESS.value)
        self.assertEqual(ep.attempts, 1)

    def test_complete_exercise(self):
        """Test completing an exercise."""
        self.tracker.start_exercise("python-basics", "var-1")
        ep = self.tracker.complete_exercise("python-basics", "var-1", time_spent=10.0)
        self.assertEqual(ep.status, ExerciseStatus.COMPLETED.value)
        self.assertAlmostEqual(ep.time_spent, 10.0)

    def test_master_exercise(self):
        """Test mastering an exercise."""
        self.tracker.start_exercise("python-basics", "var-1")
        ep = self.tracker.master_exercise("python-basics", "var-1")
        self.assertEqual(ep.status, ExerciseStatus.MASTERED.value)

    def test_get_exercise_progress(self):
        """Test getting exercise progress."""
        self.tracker.start_exercise("python-basics", "var-1")
        ep = self.tracker.get_exercise_progress("python-basics", "var-1")
        self.assertIsNotNone(ep)
        self.assertEqual(ep.status, ExerciseStatus.IN_PROGRESS.value)

    def test_get_nonexistent_exercise(self):
        """Test getting progress for nonexistent exercise."""
        ep = self.tracker.get_exercise_progress("python-basics", "nonexistent")
        self.assertIsNone(ep)

    def test_completion_percentage(self):
        """Test course completion percentage calculation."""
        course = self.tracker._get_or_create_course("python-basics")
        self.tracker.complete_exercise("python-basics", "ex-1")
        self.tracker.complete_exercise("python-basics", "ex-2")

        pct = course.completion_percentage(4)
        self.assertAlmostEqual(pct, 50.0)

    def test_skill_mastery(self):
        """Test skill mastery calculation."""
        self.tracker.complete_exercise("python-basics", "ex-1")
        self.tracker.master_exercise("python-basics", "ex-2")

        mastery = self.tracker.get_skill_mastery("python-basics", 4)
        # completed=0.7, mastered=1.0, rest=0.0
        # (0.7 + 1.0) / 4 * 100 = 42.5
        self.assertAlmostEqual(mastery, 42.5)

    def test_streak(self):
        """Test streak calculation."""
        stats = self.tracker.get_streak()
        self.assertGreaterEqual(stats, 0)

    def test_stats(self):
        """Test statistics calculation."""
        self.tracker.start_exercise("python-basics", "ex-1")
        self.tracker.complete_exercise("python-basics", "ex-1")
        self.tracker.start_exercise("python-basics", "ex-2")
        self.tracker.complete_exercise("python-basics", "ex-2")

        stats = self.tracker.get_stats()
        self.assertEqual(stats["exercises_completed"], 2)
        self.assertGreater(stats["total_attempts"], 0)

    def test_export_data(self):
        """Test data export."""
        self.tracker.complete_exercise("python-basics", "ex-1")
        data = self.tracker.export_data()
        self.assertIn("version", data)
        self.assertIn("stats", data)
        self.assertIn("courses", data)

    def test_reset_course(self):
        """Test resetting a course."""
        self.tracker.complete_exercise("python-basics", "ex-1")
        self.tracker.reset_course("python-basics")
        progress = self.tracker.get_course_progress("python-basics")
        self.assertIsNone(progress)

    def test_persistence(self):
        """Test that data persists across tracker instances."""
        self.tracker.complete_exercise("python-basics", "ex-1", time_spent=5.0)

        # Create a new tracker with the same file
        new_tracker = ProgressTracker(storage_path=self.tmpfile.name)
        ep = new_tracker.get_exercise_progress("python-basics", "ex-1")
        self.assertIsNotNone(ep)
        self.assertEqual(ep.status, ExerciseStatus.COMPLETED.value)


class TestLearningEngine(unittest.TestCase):
    """Tests for the LearningEngine class."""

    def setUp(self):
        """Set up test fixtures."""
        self.tmpdir = tempfile.mkdtemp()
        config_path = os.path.join(self.tmpdir, "config.json")
        progress_path = os.path.join(self.tmpdir, "progress.json")

        self.config = ConfigManager(config_path=config_path)
        self.config.set("storage.progress_path", progress_path)
        self.config.save()

        self.i18n = I18n("en")
        self.engine = LearningEngine(config_mgr=self.config, i18n=self.i18n)

    def tearDown(self):
        """Clean up temporary files."""
        import shutil
        shutil.rmtree(self.tmpdir, ignore_errors=True)

    def test_engine_initialization(self):
        """Test that engine initializes correctly."""
        self.assertIsNotNone(self.engine.registry)
        self.assertIsNotNone(self.engine.executor)
        self.assertIsNotNone(self.engine.validator)
        self.assertIsNotNone(self.engine.progress)

    def test_list_courses(self, capsys=None):
        """Test listing courses (no crash)."""
        # Just ensure it doesn't raise
        try:
            self.engine.list_courses()
        except Exception as e:
            self.fail(f"list_courses raised {e}")

    def test_course_not_found(self):
        """Test starting a nonexistent course."""
        result = self.engine.start_course("nonexistent")
        self.assertEqual(result, 1)

    def test_export_records_json(self):
        """Test exporting records as JSON."""
        result = self.engine.export_records(fmt="json")
        self.assertEqual(result, 0)

    def test_export_records_csv(self):
        """Test exporting records as CSV."""
        result = self.engine.export_records(fmt="csv")
        self.assertEqual(result, 0)

    def test_export_records_invalid_format(self):
        """Test exporting with invalid format."""
        result = self.engine.export_records(fmt="xml")
        self.assertEqual(result, 1)

    def test_format_time(self):
        """Test time formatting."""
        self.assertEqual(self.engine._format_time(30), "30s")
        self.assertEqual(self.engine._format_time(90), "1m 30s")
        self.assertEqual(self.engine._format_time(3700), "1h 1m")


if __name__ == "__main__":
    unittest.main()
