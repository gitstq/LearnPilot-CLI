"""
Core learning engine for LearnPilot CLI.

Manages course loading, exercise state machine, code execution pipeline,
AI hint integration, and learning path recommendations.
"""

import json
import os
import random
import sys
import time
from typing import Any, Optional

from learnpilot_cli.core.executor import CodeExecutor, ExecutionResult, Language
from learnpilot_cli.core.progress import (
    ExerciseStatus,
    ProgressTracker,
)
from learnpilot_cli.core.validator import Validator, ValidationResult
from learnpilot_cli.courses.registry import CourseRegistry
from learnpilot_cli.ui.theme import Theme
from learnpilot_cli.ui.widgets import Widgets
from learnpilot_cli.utils.config import ConfigManager
from learnpilot_cli.utils.i18n import I18n


class LearningEngine:
    """
    Main learning engine that orchestrates the learning experience.

    Handles course management, exercise execution, validation,
    progress tracking, and AI integration.
    """

    def __init__(
        self,
        config_mgr: Optional[ConfigManager] = None,
        i18n: Optional[I18n] = None,
    ) -> None:
        """
        Initialize the learning engine.

        Args:
            config_mgr: Configuration manager instance.
            i18n: Internationalization instance.
        """
        self.config = config_mgr or ConfigManager()
        self.i18n = i18n or I18n()
        self.theme = Theme(self.config)
        self.widgets = Widgets(self.theme)
        self.executor = CodeExecutor(
            timeout=self.config.get("execution.timeout", 5.0),
        )
        self.validator = Validator()
        self.progress = ProgressTracker(
            storage_path=self.config.get("storage.progress_path", ""),
        )
        self.registry = CourseRegistry()

        # AI provider (lazy loaded)
        self._ai_provider = None

    @property
    def ai_provider(self):
        """Lazy-load the AI provider."""
        if self._ai_provider is None:
            self._ai_provider = self._load_ai_provider()
        return self._ai_provider

    def _load_ai_provider(self):
        """Load the configured AI provider."""
        try:
            provider_name = self.config.get("ai.provider", "")
            if not provider_name:
                return None

            if provider_name == "openai":
                from learnpilot_cli.ai.openai_provider import OpenAIProvider
                return OpenAIProvider(
                    api_key=self.config.get("ai.openai_api_key", ""),
                    base_url=self.config.get("ai.openai_base_url", ""),
                    model=self.config.get("ai.openai_model", "gpt-4"),
                )
            elif provider_name == "anthropic":
                from learnpilot_cli.ai.anthropic_provider import AnthropicProvider
                return AnthropicProvider(
                    api_key=self.config.get("ai.anthropic_api_key", ""),
                    model=self.config.get("ai.anthropic_model", "claude-3-sonnet"),
                )
            else:
                return None
        except Exception:
            return None

    def list_courses(self) -> None:
        """Display all available courses in a formatted table."""
        courses = self.registry.get_all_courses()
        if not courses:
            print(self.theme.warning(self.i18n.t("msg.no_courses")))
            return

        header = [
            self.i18n.t("table.id"),
            self.i18n.t("table.title"),
            self.i18n.t("table.language"),
            self.i18n.t("table.difficulty"),
            self.i18n.t("table.chapters"),
        ]
        rows = []
        for course in courses:
            rows.append([
                course["id"],
                course["title"],
                course["language"],
                course["difficulty"],
                str(len(course.get("chapters", []))),
            ])

        self.widgets.table(header, rows)
        print()

    def start_course(
        self,
        course_id: str,
        chapter_id: Optional[str] = None,
    ) -> int:
        """
        Start an interactive learning session for a course.

        Args:
            course_id: The course identifier.
            chapter_id: Optional chapter to start from.

        Returns:
            Exit code (0 for success).
        """
        course = self.registry.get_course(course_id)
        if course is None:
            print(self.theme.error(
                self.i18n.t("msg.course_not_found", id=course_id)
            ))
            return 1

        self._print_course_header(course)

        chapters = course.get("chapters", [])
        start_idx = 0

        if chapter_id:
            for idx, ch in enumerate(chapters):
                if ch["id"] == chapter_id:
                    start_idx = idx
                    break
            else:
                print(self.theme.warning(
                    self.i18n.t("msg.chapter_not_found", id=chapter_id)
                ))

        for chapter in chapters[start_idx:]:
            result = self._run_chapter(course, chapter)
            if result != 0:
                return result

        self._print_course_complete(course)
        return 0

    def _print_course_header(self, course: dict) -> None:
        """Print the course header banner."""
        print()
        print(self.theme.colored("=" * 60, self.theme.Colors.BRIGHT_BLUE))
        title = course["title"]
        desc = course.get("description", "")
        print(self.theme.colored(f"  {title}", self.theme.Colors.BRIGHT_WHITE, bold=True))
        if desc:
            print(self.theme.colored(f"  {desc}", self.theme.Colors.GRAY))
        print(self.theme.colored(f"  Language: {course['language']} | "
                                 f"Difficulty: {course['difficulty']}",
                                 self.theme.Colors.CYAN))
        print(self.theme.colored("=" * 60, self.theme.Colors.BRIGHT_BLUE))
        print()

    def _run_chapter(self, course: dict, chapter: dict) -> int:
        """Run all lessons in a chapter interactively."""
        print(self.theme.colored(
            f"\n--- {chapter['title']} ---",
            self.theme.Colors.BRIGHT_YELLOW,
        ))

        lessons = chapter.get("lessons", [])
        for lesson in lessons:
            result = self._run_lesson(course, chapter, lesson)
            if result == -1:
                # User chose to skip
                continue
            if result != 0:
                return result

        print(self.theme.success(
            self.i18n.t("msg.chapter_complete", title=chapter["title"])
        ))
        return 0

    def _run_lesson(
        self,
        course: dict,
        chapter: dict,
        lesson: dict,
    ) -> int:
        """Run a single lesson interactively."""
        exercise_id = f"{course['id']}:{chapter['id']}:{lesson['id']}"
        print()
        print(self.theme.colored(
            f"[{lesson['id']}] {lesson['title']}",
            self.theme.Colors.BRIGHT_GREEN,
        ))
        print(self.theme.colored(
            lesson.get("description", ""),
            self.theme.Colors.WHITE,
        ))

        # Show starter code
        starter = lesson.get("starter_code", "")
        if starter.strip():
            print(self.theme.colored(
                "\n--- Code ---",
                self.theme.Colors.GRAY,
            ))
            for line in starter.split("\n"):
                print(self.theme.highlight_code(line, course["language"]))
            print(self.theme.colored(
                "--- End ---",
                self.theme.Colors.GRAY,
            ))

        # Interactive loop
        max_attempts = self.config.get("learning.max_attempts", 10)
        attempts = 0

        while attempts < max_attempts:
            attempts += 1
            print()
            print(self.theme.colored(
                f"[Attempt {attempts}/{max_attempts}]",
                self.theme.Colors.CYAN,
            ))

            # Get user code
            user_code = self._get_user_input(starter)

            if user_code.strip().lower() in ("quit", "exit", "q"):
                return 0
            if user_code.strip().lower() in ("skip", "s"):
                print(self.theme.warning(self.i18n.t("msg.skipped")))
                return -1
            if user_code.strip().lower() == "solution":
                self._show_solution(lesson)
                return -1
            if user_code.strip().lower() == "hint":
                self._show_hint(lesson)
                continue
            if user_code.strip().lower() == "reset":
                continue

            # Record start
            start_time = time.monotonic()
            self.progress.start_exercise(course["id"], exercise_id)

            # Execute code
            lang = self._get_language_enum(course["language"])
            result = self.executor.execute(user_code, language=lang)
            elapsed = time.monotonic() - start_time

            # Show execution output
            if result.stdout.strip():
                print(self.theme.colored(
                    f"\nOutput:\n{result.stdout}",
                    self.theme.Colors.BRIGHT_WHITE,
                ))
            if result.stderr.strip():
                print(self.theme.error(f"\nError:\n{result.stderr}"))
            if result.timed_out:
                print(self.theme.error(
                    self.i18n.t("msg.timeout", seconds=self.executor.timeout)
                ))

            # Validate
            tests = lesson.get("tests", [])
            if tests:
                validation_results = self.validator.validate(
                    result.stdout,
                    result.stderr,
                    result.exit_code,
                    tests,
                )
                all_passed = self.validator.validate_all_passed(validation_results)

                print()
                for vr in validation_results:
                    if vr.passed:
                        print(self.theme.success(f"  [PASS] {vr.test}"))
                    else:
                        print(self.theme.error(f"  [FAIL] {vr.test}"))
                        if vr.message:
                            print(self.theme.colored(
                                f"        {vr.message}",
                                self.theme.Colors.YELLOW,
                            ))

                if all_passed:
                    self.progress.complete_exercise(
                        course["id"], exercise_id, elapsed,
                    )
                    print()
                    print(self.theme.success(
                        self.i18n.t("msg.exercise_complete")
                    ))

                    # Check for mastery (completed on first attempt)
                    if attempts == 1:
                        self.progress.master_exercise(course["id"], exercise_id)
                        print(self.theme.colored(
                            self.i18n.t("msg.mastered"),
                            self.theme.Colors.BRIGHT_MAGENTA,
                        ))

                    return 0
                else:
                    print()
                    print(self.theme.warning(
                        self.i18n.t("msg.try_again")
                    ))
            else:
                # No tests, just mark as completed if code ran
                if result.success:
                    self.progress.complete_exercise(
                        course["id"], exercise_id, elapsed,
                    )
                    print()
                    print(self.theme.success(
                        self.i18n.t("msg.exercise_complete")
                    ))
                    return 0

        print(self.theme.warning(
            self.i18n.t("msg.max_attempts", max=max_attempts)
        ))
        return -1

    def _get_user_input(self, starter_code: str) -> str:
        """Get code input from the user."""
        print()
        print(self.theme.colored(
            self.i18n.t("prompt.enter_code"),
            self.theme.Colors.CYAN,
        ))
        print(self.theme.colored(
            "(hint/skip/solution/quit/reset)",
            self.theme.Colors.GRAY,
        ))

        lines = []
        try:
            while True:
                try:
                    line = input(self.theme.colored(">>> ", self.theme.Colors.GREEN))
                except EOFError:
                    break

                if line.strip() == "" and lines:
                    break
                if line.strip().lower() in ("run", "exec"):
                    break
                lines.append(line)
        except KeyboardInterrupt:
            print()
            return "quit"

        code = "\n".join(lines) if lines else starter_code
        return code

    def _show_hint(self, lesson: dict) -> None:
        """Show a hint for the current lesson."""
        hints = lesson.get("hints", [])
        if hints:
            hint = hints[0]  # Show first hint
            print(self.theme.colored(
                f"\nHint: {hint}",
                self.theme.Colors.YELLOW,
            ))
        else:
            print(self.theme.warning(
                self.i18n.t("msg.no_hints")
            ))

    def _show_solution(self, lesson: dict) -> None:
        """Show the solution for the current lesson."""
        solution = lesson.get("solution", "")
        if solution:
            print(self.theme.colored(
                f"\nSolution:",
                self.theme.Colors.BRIGHT_YELLOW,
            ))
            for line in solution.split("\n"):
                print(self.theme.colored(
                    f"  {line}",
                    self.theme.Colors.WHITE,
                ))
        else:
            print(self.theme.warning(
                self.i18n.t("msg.no_solution")
            ))

    def _get_language_enum(self, language: str) -> Language:
        """Convert a language string to Language enum."""
        mapping = {
            "python": Language.PYTHON,
            "javascript": Language.JAVASCRIPT,
            "sql": Language.SQL,
            "go": Language.GO,
        }
        return mapping.get(language, Language.PYTHON)

    def _print_course_complete(self, course: dict) -> None:
        """Print course completion message."""
        print()
        print(self.theme.colored(
            "=" * 60,
            self.theme.Colors.BRIGHT_GREEN,
        ))
        print(self.theme.colored(
            f"  {self.i18n.t('msg.course_complete', title=course['title'])}",
            self.theme.Colors.BRIGHT_GREEN,
            bold=True,
        ))

        # Show progress
        cp = self.progress.get_course_progress(course["id"])
        if cp:
            total = sum(
                len(ch.get("lessons", []))
                for ch in course.get("chapters", [])
            )
            pct = cp.completion_percentage(total)
            bar = self.widgets.progress_bar(pct / 100.0)
            print(f"\n  {bar} {pct:.0f}%")

        print(self.theme.colored(
            "=" * 60,
            self.theme.Colors.BRIGHT_GREEN,
        ))
        print()

    def start_challenge(
        self,
        language: Optional[str] = None,
        difficulty: Optional[str] = None,
    ) -> int:
        """
        Start a random coding challenge.

        Args:
            language: Optional language filter.
            difficulty: Optional difficulty filter.

        Returns:
            Exit code.
        """
        all_lessons = self.registry.get_all_lessons(
            language=language,
            difficulty=difficulty,
        )

        if not all_lessons:
            print(self.theme.warning(
                self.i18n.t("msg.no_challenges")
            ))
            return 1

        # Pick a random lesson
        lesson_data = random.choice(all_lessons)
        course = lesson_data["course"]
        chapter = lesson_data["chapter"]
        lesson = lesson_data["lesson"]

        print(self.theme.colored(
            f"\n{self.i18n.t('msg.random_challenge')}",
            self.theme.Colors.BRIGHT_MAGENTA,
            bold=True,
        ))
        print(self.theme.colored(
            f"Course: {course['title']} > {chapter['title']}",
            self.theme.Colors.CYAN,
        ))

        return self._run_lesson(course, chapter, lesson)

    def show_progress(self, course_id: Optional[str] = None) -> None:
        """Display learning progress."""
        if course_id:
            self._show_course_progress(course_id)
        else:
            self._show_all_progress()

    def _show_course_progress(self, course_id: str) -> None:
        """Show progress for a specific course."""
        course = self.registry.get_course(course_id)
        if course is None:
            print(self.theme.error(
                self.i18n.t("msg.course_not_found", id=course_id)
            ))
            return

        cp = self.progress.get_course_progress(course_id)
        total = sum(
            len(ch.get("lessons", []))
            for ch in course.get("chapters", [])
        )

        print()
        print(self.theme.colored(
            f"Progress: {course['title']}",
            self.theme.Colors.BRIGHT_CYAN,
            bold=True,
        ))

        if cp:
            pct = cp.completion_percentage(total)
            bar = self.widgets.progress_bar(pct / 100.0)
            print(f"\n  {bar} {pct:.0f}%")

            mastery = self.progress.get_skill_mastery(course_id, total)
            print(f"  Mastery: {mastery:.0f}%")

            # Show chapter breakdown
            for chapter in course.get("chapters", []):
                ch_total = len(chapter.get("lessons", []))
                ch_done = 0
                for lesson in chapter.get("lessons", []):
                    eid = f"{course_id}:{chapter['id']}:{lesson['id']}"
                    ep = self.progress.get_exercise_progress(course_id, eid)
                    if ep and ep.status in (
                        ExerciseStatus.COMPLETED.value,
                        ExerciseStatus.MASTERED.value,
                    ):
                        ch_done += 1

                ch_pct = (ch_done / ch_total * 100) if ch_total > 0 else 0
                ch_bar = self.widgets.progress_bar(ch_pct / 100.0, width=20)
                print(f"  {chapter['title']}: {ch_bar} {ch_done}/{ch_total}")
        else:
            print(self.theme.colored(
                self.i18n.t("msg.not_started"),
                self.theme.Colors.GRAY,
            ))

        print()

    def _show_all_progress(self) -> None:
        """Show progress for all courses."""
        courses = self.registry.get_all_courses()
        all_progress = self.progress.get_all_progress()

        print()
        print(self.theme.colored(
            self.i18n.t("header.learning_progress"),
            self.theme.Colors.BRIGHT_CYAN,
            bold=True,
        ))

        header = [
            self.i18n.t("table.course"),
            self.i18n.t("table.progress"),
            self.i18n.t("table.mastery"),
            self.i18n.t("table.status"),
        ]
        rows = []

        for course in courses:
            cid = course["id"]
            total = sum(
                len(ch.get("lessons", []))
                for ch in course.get("chapters", [])
            )
            cp = all_progress.get(cid)

            if cp:
                pct = cp.completion_percentage(total)
                mastery = self.progress.get_skill_mastery(cid, total)
                status = self.i18n.t("status.in_progress")
                if pct >= 100:
                    status = self.i18n.t("status.completed")
            else:
                pct = 0.0
                mastery = 0.0
                status = self.i18n.t("status.not_started")

            rows.append([
                course["title"],
                f"{pct:.0f}%",
                f"{mastery:.0f}%",
                status,
            ])

        self.widgets.table(header, rows)

        # Show overall stats
        stats = self.progress.get_stats()
        print()
        print(self.theme.colored(
            f"  {self.i18n.t('stats.total_time')}: "
            f"{self._format_time(stats['total_time_spent'])}",
            self.theme.Colors.WHITE,
        ))
        print(self.theme.colored(
            f"  {self.i18n.t('stats.streak')}: "
            f"{stats['current_streak']} {self.i18n.t('stats.days')}",
            self.theme.Colors.WHITE,
        ))

        print()

    def show_stats(self) -> None:
        """Show the learning statistics dashboard."""
        stats = self.progress.get_stats()

        print()
        print(self.theme.colored(
            "=" * 50,
            self.theme.Colors.BRIGHT_BLUE,
        ))
        print(self.theme.colored(
            f"  {self.i18n.t('header.stats_dashboard')}",
            self.theme.Colors.BRIGHT_WHITE,
            bold=True,
        ))
        print(self.theme.colored(
            "=" * 50,
            self.theme.Colors.BRIGHT_BLUE,
        ))

        stat_items = [
            (self.i18n.t("stats.courses_started"), str(stats["courses_started"])),
            (self.i18n.t("stats.exercises_completed"), str(stats["exercises_completed"])),
            (self.i18n.t("stats.exercises_mastered"), str(stats["exercises_mastered"])),
            (self.i18n.t("stats.total_attempts"), str(stats["total_attempts"])),
            (self.i18n.t("stats.total_time"), self._format_time(stats["total_time_spent"])),
            (self.i18n.t("stats.streak"), f"{stats['current_streak']} {self.i18n.t('stats.days')}"),
        ]

        for label, value in stat_items:
            print(f"  {label}: {value}")

        # Show daily activity for the last 7 days
        print()
        print(self.theme.colored(
            f"  {self.i18n.t('stats.recent_activity')}:",
            self.theme.Colors.BRIGHT_YELLOW,
        ))

        from datetime import datetime, timedelta
        daily = self.progress._data.get("daily_activity", {})
        today = datetime.now().date()

        for i in range(6, -1, -1):
            check_date = today - timedelta(days=i)
            date_str = check_date.isoformat()
            count = daily.get(date_str, 0)
            bar = self.widgets.progress_bar(
                min(count / 10.0, 1.0), width=15,
            )
            marker = " <--" if i == 0 else ""
            print(f"    {date_str} {bar} {count}{marker}")

        print()

    def export_records(
        self,
        fmt: str = "json",
        output_path: Optional[str] = None,
    ) -> int:
        """
        Export learning records.

        Args:
            fmt: Export format ('json' or 'csv').
            output_path: Optional output file path.

        Returns:
            Exit code.
        """
        data = self.progress.export_data()

        if fmt == "json":
            content = json.dumps(data, indent=2, ensure_ascii=False)
        elif fmt == "csv":
            content = self._export_csv(data)
        else:
            print(self.theme.error(
                self.i18n.t("msg.unsupported_format", fmt=fmt)
            ))
            return 1

        if output_path:
            try:
                with open(output_path, "w", encoding="utf-8") as f:
                    f.write(content)
                print(self.theme.success(
                    self.i18n.t("msg.exported_to", path=output_path)
                ))
            except OSError as exc:
                print(self.theme.error(
                    f"Failed to write: {exc}"
                ))
                return 1
        else:
            print(content)

        return 0

    def _export_csv(self, data: dict) -> str:
        """Export progress data as CSV."""
        lines = [
            "course_id,exercise_id,status,attempts,completed_at,time_spent",
        ]
        for cid, cdata in data.get("courses", {}).items():
            for eid, edata in cdata.get("exercises", {}).items():
                lines.append(
                    f"{cid},{eid},{edata['status']},"
                    f"{edata['attempts']},{edata.get('completed_at', '')},"
                    f"{edata.get('time_spent', 0.0)}"
                )
        return "\n".join(lines)

    def _format_time(self, seconds: float) -> str:
        """Format seconds into a human-readable string."""
        if seconds < 60:
            return f"{int(seconds)}s"
        if seconds < 3600:
            minutes = int(seconds // 60)
            secs = int(seconds % 60)
            return f"{minutes}m {secs}s"
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        return f"{hours}h {minutes}m"

    def get_ai_hint(
        self,
        course: dict,
        chapter: dict,
        lesson: dict,
        user_code: str,
        error_output: str = "",
    ) -> Optional[str]:
        """
        Get an AI-generated hint for the current exercise.

        Args:
            course: Course data.
            chapter: Chapter data.
            lesson: Lesson data.
            user_code: The user's current code.
            error_output: Any error output from execution.

        Returns:
            AI-generated hint string, or None if AI is unavailable.
        """
        provider = self.ai_provider
        if provider is None:
            return None

        try:
            prompt = self._build_hint_prompt(
                course, chapter, lesson, user_code, error_output,
            )
            return provider.generate(prompt)
        except Exception:
            return None

    def _build_hint_prompt(
        self,
        course: dict,
        chapter: dict,
        lesson: dict,
        user_code: str,
        error_output: str,
    ) -> str:
        """Build a prompt for AI hint generation."""
        error_section = ""
        if error_output:
            error_section = f"Error output:\n{error_output}\n"

        return (
            f"You are a programming tutor. The student is working on:\n"
            f"Course: {course['title']}\n"
            f"Chapter: {chapter['title']}\n"
            f"Exercise: {lesson['title']}\n"
            f"Description: {lesson.get('description', '')}\n\n"
            f"The student wrote:\n```\n{user_code}\n```\n"
            f"{error_section}\n"
            f"Give a brief, helpful hint (1-2 sentences). "
            f"Do NOT give the full solution."
        )
