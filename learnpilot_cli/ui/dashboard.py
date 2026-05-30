"""
TUI Dashboard for LearnPilot CLI.

Provides a text-based dashboard for displaying learning statistics,
progress, and other visual summaries in the terminal.
"""

from typing import Any, Optional

from learnpilot_cli.ui.theme import Theme
from learnpilot_cli.ui.widgets import Widgets


class Dashboard:
    """
    Text-based dashboard for displaying learning statistics.

    Renders various dashboard views using terminal UI components.
    """

    def __init__(self, theme: Optional[Theme] = None) -> None:
        """
        Initialize the dashboard.

        Args:
            theme: Optional Theme instance. Creates default if not provided.
        """
        self.theme = theme or Theme()
        self.widgets = Widgets(self.theme)

    def render_stats(self, stats: dict[str, Any]) -> None:
        """
        Render the learning statistics dashboard.

        Args:
            stats: Statistics dictionary from ProgressTracker.get_stats().
        """
        width = 50
        print()
        print(self.theme.colored(
            "=" * width,
            self.theme.Colors.BRIGHT_BLUE,
        ))
        print(self.theme.colored(
            "  LearnPilot - Learning Statistics",
            self.theme.Colors.BRIGHT_WHITE,
            bold=True,
        ))
        print(self.theme.colored(
            "=" * width,
            self.theme.Colors.BRIGHT_BLUE,
        ))

        # Key metrics
        metrics = [
            ("Courses Started", str(stats.get("courses_started", 0))),
            ("Exercises Completed", str(stats.get("exercises_completed", 0))),
            ("Exercises Mastered", str(stats.get("exercises_mastered", 0))),
            ("Total Attempts", str(stats.get("total_attempts", 0))),
            ("Learning Streak", f"{stats.get('current_streak', 0)} days"),
        ]

        for label, value in metrics:
            print(f"  {label}: {value}")

        # Time spent
        total_time = stats.get("total_time_spent", 0)
        hours = int(total_time // 3600)
        minutes = int((total_time % 3600) // 60)
        print(f"  Total Time: {hours}h {minutes}m")

        print(self.theme.colored(
            "=" * width,
            self.theme.Colors.BRIGHT_BLUE,
        ))

    def render_progress_overview(
        self,
        courses_progress: list[dict[str, Any]],
    ) -> None:
        """
        Render an overview of progress across all courses.

        Args:
            courses_progress: List of course progress dictionaries,
                each containing 'title', 'completion', and 'mastery' keys.
        """
        print()
        print(self.theme.colored(
            "  Learning Progress Overview",
            self.theme.Colors.BRIGHT_WHITE,
            bold=True,
        ))
        print()

        for cp in courses_progress:
            title = cp.get("title", "Unknown")
            completion = cp.get("completion", 0.0)
            mastery = cp.get("mastery", 0.0)

            print(f"  {title}")
            bar = self.widgets.progress_bar(completion / 100.0, width=25)
            print(f"    {bar}")
            print(
                f"    Completion: {completion:.0f}% | "
                f"Mastery: {mastery:.0f}%"
            )
            print()

    def render_daily_activity(
        self,
        daily_activity: dict[str, int],
        days: int = 7,
    ) -> None:
        """
        Render a daily activity heatmap for the last N days.

        Args:
            daily_activity: Dictionary mapping date strings to activity counts.
            days: Number of days to display.
        """
        from datetime import datetime, timedelta

        print()
        print(self.theme.colored(
            "  Daily Activity (Last 7 Days)",
            self.theme.Colors.BRIGHT_WHITE,
            bold=True,
        ))
        print()

        today = datetime.now().date()

        for i in range(days - 1, -1, -1):
            check_date = today - timedelta(days=i)
            date_str = check_date.isoformat()
            count = daily_activity.get(date_str, 0)

            # Activity level
            if count == 0:
                bar_char = " "
                color = self.theme.Colors.GRAY
            elif count <= 3:
                bar_char = "\u2593"
                color = self.theme.Colors.BRIGHT_GREEN
            elif count <= 7:
                bar_char = "\u2593"
                color = self.theme.Colors.BRIGHT_YELLOW
            else:
                bar_char = "\u2593"
                color = self.theme.Colors.BRIGHT_RED

            date_display = self.theme.colored(
                f"  {date_str}", self.theme.Colors.WHITE,
            )
            count_display = self.theme.colored(
                f" {count:>3}", color,
            )
            bar_display = self.theme.colored(
                bar_char * min(count, 20), color,
            )

            marker = " <--" if i == 0 else ""
            print(f"{date_display} {bar_display}{count_display}{marker}")

    def render_course_detail(
        self,
        course: dict,
        progress: dict[str, Any],
    ) -> None:
        """
        Render detailed progress for a single course.

        Args:
            course: Course data dictionary.
            progress: Progress data for the course.
        """
        print()
        title = course.get("title", "Unknown Course")
        print(self.theme.colored(
            f"  {title}",
            self.theme.Colors.BRIGHT_WHITE,
            bold=True,
        ))
        print(self.theme.colored(
            f"  Language: {course.get('language', 'N/A')} | "
            f"Difficulty: {course.get('difficulty', 'N/A')}",
            self.theme.Colors.CYAN,
        ))
        print()

        chapters = course.get("chapters", [])
        for chapter in chapters:
            ch_title = chapter.get("title", "Unknown")
            lessons = chapter.get("lessons", [])

            ch_completed = 0
            for lesson in lessons:
                eid = f"{course['id']}:{chapter['id']}:{lesson['id']}"
                ep = progress.get("exercises", {}).get(eid)
                if ep and ep.get("status") in ("completed", "mastered"):
                    ch_completed += 1

            ch_total = len(lessons)
            ratio = ch_completed / ch_total if ch_total > 0 else 0
            bar = self.widgets.progress_bar(ratio, width=20)

            print(f"  {ch_title}")
            print(f"    {bar} {ch_completed}/{ch_total}")

            # Show individual lesson status
            for lesson in lessons:
                lid = lesson.get("id", "")
                ltitle = lesson.get("title", "")
                eid = f"{course['id']}:{chapter['id']}:{lid}"
                ep = progress.get("exercises", {}).get(eid)

                if ep:
                    status = ep.get("status", "not_started")
                    if status == "mastered":
                        icon = self.theme.success("[*]")
                    elif status == "completed":
                        icon = self.theme.success("[+]")
                    elif status == "in_progress":
                        icon = self.theme.warning("[~]")
                    else:
                        icon = self.theme.dim("[ ]")
                else:
                    icon = self.theme.dim("[ ]")

                print(f"      {icon} {ltitle}")

            print()

    def render_welcome(self) -> None:
        """Render the welcome screen."""
        width = 50
        print()
        print(self.theme.colored(
            "=" * width,
            self.theme.Colors.BRIGHT_BLUE,
        ))
        print(self.theme.colored(
            "  Welcome to LearnPilot CLI!",
            self.theme.Colors.BRIGHT_WHITE,
            bold=True,
        ))
        print(self.theme.colored(
            "  Interactive Programming Learning Engine",
            self.theme.Colors.CYAN,
        ))
        print(self.theme.colored(
            "=" * width,
            self.theme.Colors.BRIGHT_BLUE,
        ))
        print()
        print("  Available commands:")
        print(self.theme.colored("    learnpilot list", self.theme.Colors.GREEN)
              + "     - List available courses")
        print(self.theme.colored("    learnpilot start", self.theme.Colors.GREEN)
              + "    - Start learning")
        print(self.theme.colored("    learnpilot challenge", self.theme.Colors.GREEN)
              + " - Random challenge")
        print(self.theme.colored("    learnpilot progress", self.theme.Colors.GREEN)
              + " - View progress")
        print(self.theme.colored("    learnpilot stats", self.theme.Colors.GREEN)
              + "    - Statistics")
        print(self.theme.colored("    learnpilot config", self.theme.Colors.GREEN)
              + "   - Settings")
        print()
