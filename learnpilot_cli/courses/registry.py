"""
Course registry for LearnPilot CLI.

Manages registration and retrieval of all available courses.
"""

from typing import Any, Optional

from learnpilot_cli.courses.python_basics import COURSE as PYTHON_BASICS
from learnpilot_cli.courses.javascript_basics import COURSE as JS_BASICS
from learnpilot_cli.courses.sql_basics import COURSE as SQL_BASICS
from learnpilot_cli.courses.go_basics import COURSE as GO_BASICS


class CourseRegistry:
    """
    Registry that manages all available courses.

    Courses are registered at import time and can be queried
    by ID, language, or difficulty.
    """

    def __init__(self) -> None:
        """Initialize the registry with built-in courses."""
        self._courses: dict[str, dict] = {}
        self._register_builtin_courses()

    def _register_builtin_courses(self) -> None:
        """Register all built-in courses."""
        builtin = [PYTHON_BASICS, JS_BASICS, SQL_BASICS, GO_BASICS]
        for course in builtin:
            self.register(course)

    def register(self, course: dict) -> None:
        """
        Register a course in the registry.

        Args:
            course: Course data dictionary with required fields.
        """
        course_id = course.get("id")
        if not course_id:
            raise ValueError("Course must have an 'id' field")

        # Validate required fields
        required = ["id", "title", "language", "difficulty", "chapters"]
        for field_name in required:
            if field_name not in course:
                raise ValueError(f"Course must have a '{field_name}' field")

        self._courses[course_id] = course

    def unregister(self, course_id: str) -> bool:
        """
        Unregister a course from the registry.

        Args:
            course_id: The course identifier to remove.

        Returns:
            True if the course was found and removed.
        """
        if course_id in self._courses:
            del self._courses[course_id]
            return True
        return False

    def get_course(self, course_id: str) -> Optional[dict]:
        """
        Get a course by its ID.

        Args:
            course_id: The course identifier.

        Returns:
            Course data dictionary, or None if not found.
        """
        return self._courses.get(course_id)

    def get_all_courses(self) -> list[dict]:
        """Get all registered courses."""
        return list(self._courses.values())

    def get_courses_by_language(self, language: str) -> list[dict]:
        """Get courses filtered by programming language."""
        return [
            c for c in self._courses.values()
            if c.get("language") == language
        ]

    def get_courses_by_difficulty(self, difficulty: str) -> list[dict]:
        """Get courses filtered by difficulty level."""
        return [
            c for c in self._courses.values()
            if c.get("difficulty") == difficulty
        ]

    def get_all_lessons(
        self,
        language: Optional[str] = None,
        difficulty: Optional[str] = None,
    ) -> list[dict]:
        """
        Get all lessons across all courses, with optional filtering.

        Each returned item is a dict with 'course', 'chapter', 'lesson' keys.

        Args:
            language: Optional language filter.
            difficulty: Optional difficulty filter.

        Returns:
            List of lesson references.
        """
        courses = self.get_all_courses()

        if language:
            courses = [c for c in courses if c.get("language") == language]
        if difficulty:
            courses = [c for c in courses if c.get("difficulty") == difficulty]

        lessons: list[dict] = []
        for course in courses:
            for chapter in course.get("chapters", []):
                for lesson in chapter.get("lessons", []):
                    lessons.append({
                        "course": course,
                        "chapter": chapter,
                        "lesson": lesson,
                    })

        return lessons

    def get_total_lesson_count(self) -> int:
        """Get the total number of lessons across all courses."""
        count = 0
        for course in self._courses.values():
            for chapter in course.get("chapters", []):
                count += len(chapter.get("lessons", []))
        return count

    def course_exists(self, course_id: str) -> bool:
        """Check if a course exists in the registry."""
        return course_id in self._courses
