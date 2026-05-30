"""
Progress tracker for LearnPilot.

Tracks learning progress locally using JSON storage.
Records exercise completion, learning time, skill mastery, and streaks.
"""

import json
import os
import time
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
from typing import Any, Optional


class ExerciseStatus(Enum):
    """Status of an exercise in the learning progress."""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    MASTERED = "mastered"


@dataclass
class ExerciseProgress:
    """Progress record for a single exercise."""
    exercise_id: str
    status: str = ExerciseStatus.NOT_STARTED.value
    attempts: int = 0
    completed_at: Optional[str] = None
    last_attempt_at: Optional[str] = None
    time_spent: float = 0.0

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        return {
            "exercise_id": self.exercise_id,
            "status": self.status,
            "attempts": self.attempts,
            "completed_at": self.completed_at,
            "last_attempt_at": self.last_attempt_at,
            "time_spent": self.time_spent,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "ExerciseProgress":
        """Create from dictionary."""
        return cls(
            exercise_id=data["exercise_id"],
            status=data.get("status", ExerciseStatus.NOT_STARTED.value),
            attempts=data.get("attempts", 0),
            completed_at=data.get("completed_at"),
            last_attempt_at=data.get("last_attempt_at"),
            time_spent=data.get("time_spent", 0.0),
        )


@dataclass
class CourseProgress:
    """Progress record for a course."""
    course_id: str
    exercises: dict[str, ExerciseProgress] = field(default_factory=dict)
    started_at: Optional[str] = None
    last_activity_at: Optional[str] = None

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        return {
            "course_id": self.course_id,
            "exercises": {
                eid: ep.to_dict() for eid, ep in self.exercises.items()
            },
            "started_at": self.started_at,
            "last_activity_at": self.last_activity_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "CourseProgress":
        """Create from dictionary."""
        exercises = {}
        for eid, ep_data in data.get("exercises", {}).items():
            exercises[eid] = ExerciseProgress.from_dict(ep_data)
        return cls(
            course_id=data["course_id"],
            exercises=exercises,
            started_at=data.get("started_at"),
            last_activity_at=data.get("last_activity_at"),
        )

    def completion_percentage(self, total_exercises: int) -> float:
        """Calculate completion percentage for this course."""
        if total_exercises == 0:
            return 0.0
        completed = sum(
            1 for ep in self.exercises.values()
            if ep.status in (
                ExerciseStatus.COMPLETED.value,
                ExerciseStatus.MASTERED.value,
            )
        )
        return (completed / total_exercises) * 100.0


class ProgressTracker:
    """
    Tracks and persists learning progress.

    Stores progress data in a JSON file and provides methods
    for updating and querying learning statistics.
    """

    def __init__(self, storage_path: str = "") -> None:
        """
        Initialize the progress tracker.

        Args:
            storage_path: Path to the JSON storage file.
                         Defaults to ~/.learnpilot/progress.json
        """
        if not storage_path:
            home = os.path.expanduser("~")
            lp_dir = os.path.join(home, ".learnpilot")
            os.makedirs(lp_dir, exist_ok=True)
            storage_path = os.path.join(lp_dir, "progress.json")

        self.storage_path = storage_path
        self._data: dict[str, Any] = {}
        self._courses: dict[str, CourseProgress] = {}
        self._load()

    def _load(self) -> None:
        """Load progress data from storage file."""
        if os.path.exists(self.storage_path):
            try:
                with open(self.storage_path, "r", encoding="utf-8") as f:
                    self._data = json.load(f)
            except (json.JSONDecodeError, OSError):
                self._data = {}
        else:
            self._data = {}

        # Initialize default structure
        self._data.setdefault("version", "1.0")
        self._data.setdefault("total_time_spent", 0.0)
        self._data.setdefault("daily_activity", {})
        self._data.setdefault("courses", {})

        # Reconstruct CourseProgress objects
        self._courses = {}
        for cid, cdata in self._data.get("courses", {}).items():
            self._courses[cid] = CourseProgress.from_dict(cdata)

    def _save(self) -> None:
        """Save progress data to storage file."""
        # Update the courses dict from objects
        self._data["courses"] = {
            cid: cp.to_dict() for cid, cp in self._courses.items()
        }

        try:
            with open(self.storage_path, "w", encoding="utf-8") as f:
                json.dump(self._data, f, indent=2, ensure_ascii=False)
        except OSError as exc:
            print(f"Warning: Could not save progress: {exc}")

    def start_exercise(
        self,
        course_id: str,
        exercise_id: str,
    ) -> ExerciseProgress:
        """
        Mark an exercise as in progress.

        Args:
            course_id: The course identifier.
            exercise_id: The exercise identifier.

        Returns:
            The updated ExerciseProgress.
        """
        course = self._get_or_create_course(course_id)
        now = datetime.now().isoformat()

        if course.started_at is None:
            course.started_at = now

        if exercise_id not in course.exercises:
            course.exercises[exercise_id] = ExerciseProgress(
                exercise_id=exercise_id,
            )

        ep = course.exercises[exercise_id]
        ep.status = ExerciseStatus.IN_PROGRESS.value
        ep.last_attempt_at = now
        ep.attempts += 1
        course.last_activity_at = now

        self._record_daily_activity()
        self._save()
        return ep

    def complete_exercise(
        self,
        course_id: str,
        exercise_id: str,
        time_spent: float = 0.0,
    ) -> ExerciseProgress:
        """
        Mark an exercise as completed.

        Args:
            course_id: The course identifier.
            exercise_id: The exercise identifier.
            time_spent: Time spent on this attempt in seconds.

        Returns:
            The updated ExerciseProgress.
        """
        course = self._get_or_create_course(course_id)
        now = datetime.now().isoformat()

        if exercise_id not in course.exercises:
            course.exercises[exercise_id] = ExerciseProgress(
                exercise_id=exercise_id,
            )

        ep = course.exercises[exercise_id]
        ep.status = ExerciseStatus.COMPLETED.value
        ep.completed_at = now
        ep.last_attempt_at = now
        ep.time_spent += time_spent
        course.last_activity_at = now

        self._data["total_time_spent"] += time_spent
        self._record_daily_activity()
        self._save()
        return ep

    def master_exercise(
        self,
        course_id: str,
        exercise_id: str,
    ) -> ExerciseProgress:
        """
        Mark an exercise as mastered (completed multiple times successfully).

        Args:
            course_id: The course identifier.
            exercise_id: The exercise identifier.

        Returns:
            The updated ExerciseProgress.
        """
        course = self._get_or_create_course(course_id)
        now = datetime.now().isoformat()

        if exercise_id not in course.exercises:
            course.exercises[exercise_id] = ExerciseProgress(
                exercise_id=exercise_id,
            )

        ep = course.exercises[exercise_id]
        ep.status = ExerciseStatus.MASTERED.value
        ep.last_attempt_at = now
        course.last_activity_at = now

        self._save()
        return ep

    def get_exercise_progress(
        self,
        course_id: str,
        exercise_id: str,
    ) -> Optional[ExerciseProgress]:
        """Get progress for a specific exercise."""
        course = self._courses.get(course_id)
        if course is None:
            return None
        return course.exercises.get(exercise_id)

    def get_course_progress(self, course_id: str) -> Optional[CourseProgress]:
        """Get progress for a specific course."""
        return self._courses.get(course_id)

    def get_all_progress(self) -> dict[str, CourseProgress]:
        """Get progress for all courses."""
        return dict(self._courses)

    def get_total_time_spent(self) -> float:
        """Get total time spent learning in seconds."""
        return self._data.get("total_time_spent", 0.0)

    def get_streak(self) -> int:
        """
        Calculate the current learning streak in days.

        Returns:
            Number of consecutive days with learning activity.
        """
        daily = self._data.get("daily_activity", {})
        if not daily:
            return 0

        streak = 0
        today = datetime.now().date()

        for i in range(365):  # Check up to a year back
            check_date = today - timedelta(days=i)
            date_str = check_date.isoformat()
            if date_str in daily:
                streak += 1
            elif i > 0:  # Allow today to not have activity yet
                break

        return streak

    def get_skill_mastery(
        self,
        course_id: str,
        total_exercises: int,
    ) -> float:
        """
        Calculate skill mastery percentage for a course.

        Mastery is weighted: completed=0.7, mastered=1.0, in_progress=0.3

        Args:
            course_id: The course identifier.
            total_exercises: Total number of exercises in the course.

        Returns:
            Mastery percentage from 0.0 to 100.0.
        """
        course = self._courses.get(course_id)
        if course is None or total_exercises == 0:
            return 0.0

        weights = {
            ExerciseStatus.NOT_STARTED.value: 0.0,
            ExerciseStatus.IN_PROGRESS.value: 0.3,
            ExerciseStatus.COMPLETED.value: 0.7,
            ExerciseStatus.MASTERED.value: 1.0,
        }

        total_weight = 0.0
        for ep in course.exercises.values():
            total_weight += weights.get(ep.status, 0.0)

        return (total_weight / total_exercises) * 100.0

    def get_stats(self) -> dict[str, Any]:
        """Get overall learning statistics."""
        total_exercises_completed = 0
        total_exercises_mastered = 0
        total_attempts = 0
        courses_started = len(self._courses)

        for course in self._courses.values():
            for ep in course.exercises.values():
                if ep.status == ExerciseStatus.COMPLETED.value:
                    total_exercises_completed += 1
                elif ep.status == ExerciseStatus.MASTERED.value:
                    total_exercises_mastered += 1
                    total_exercises_completed += 1
                total_attempts += ep.attempts

        return {
            "courses_started": courses_started,
            "exercises_completed": total_exercises_completed,
            "exercises_mastered": total_exercises_mastered,
            "total_attempts": total_attempts,
            "total_time_spent": self.get_total_time_spent(),
            "current_streak": self.get_streak(),
        }

    def _get_or_create_course(self, course_id: str) -> CourseProgress:
        """Get or create a course progress record."""
        if course_id not in self._courses:
            self._courses[course_id] = CourseProgress(course_id=course_id)
        return self._courses[course_id]

    def _record_daily_activity(self) -> None:
        """Record activity for today."""
        today = datetime.now().date().isoformat()
        daily = self._data.setdefault("daily_activity", {})
        daily[today] = daily.get(today, 0) + 1

    def export_data(self) -> dict[str, Any]:
        """Export all progress data as a dictionary."""
        return {
            "version": self._data.get("version", "1.0"),
            "exported_at": datetime.now().isoformat(),
            "stats": self.get_stats(),
            "courses": {
                cid: cp.to_dict() for cid, cp in self._courses.items()
            },
            "daily_activity": self._data.get("daily_activity", {}),
            "total_time_spent": self._data.get("total_time_spent", 0.0),
        }

    def reset_course(self, course_id: str) -> None:
        """Reset progress for a specific course."""
        if course_id in self._courses:
            del self._courses[course_id]
            self._save()

    def reset_all(self) -> None:
        """Reset all progress data."""
        self._courses = {}
        self._data = {
            "version": "1.0",
            "total_time_spent": 0.0,
            "daily_activity": {},
            "courses": {},
        }
        self._save()
