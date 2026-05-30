"""
CLI command parser and dispatcher for LearnPilot.

Uses argparse to provide subcommands for interacting with the learning engine.
"""

import argparse
import sys
from typing import Optional

from learnpilot_cli import __version__
from learnpilot_cli.core.engine import LearningEngine
from learnpilot_cli.utils.config import ConfigManager
from learnpilot_cli.utils.i18n import I18n
from learnpilot_cli.ui.theme import Theme


def build_parser() -> argparse.ArgumentParser:
    """Build and return the argument parser with all subcommands."""
    parser = argparse.ArgumentParser(
        prog="learnpilot",
        description="LearnPilot CLI - Interactive Programming Learning Engine",
        epilog="Example: learnpilot start python-basics",
    )
    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"LearnPilot CLI v{__version__}",
    )
    parser.add_argument(
        "--lang",
        choices=["zh", "en", "ja"],
        default=None,
        help="Set interface language (zh/en/ja)",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # start - Start interactive learning session
    start_parser = subparsers.add_parser(
        "start",
        help="Start an interactive learning session",
    )
    start_parser.add_argument(
        "course",
        nargs="?",
        default=None,
        help="Course ID to start (optional, will prompt if not provided)",
    )

    # list - List available courses
    subparsers.add_parser(
        "list",
        help="List all available courses",
    )

    # course - Enter a specific course
    course_parser = subparsers.add_parser(
        "course",
        help="Enter a specific course",
    )
    course_parser.add_argument(
        "name",
        help="Course ID to enter",
    )
    course_parser.add_argument(
        "--chapter",
        default=None,
        help="Chapter ID to start from",
    )

    # challenge - Random challenge mode
    challenge_parser = subparsers.add_parser(
        "challenge",
        help="Start a random coding challenge",
    )
    challenge_parser.add_argument(
        "--language",
        choices=["python", "javascript", "sql", "go"],
        default=None,
        help="Filter challenges by language",
    )
    challenge_parser.add_argument(
        "--difficulty",
        choices=["beginner", "intermediate", "advanced"],
        default=None,
        help="Filter challenges by difficulty",
    )

    # progress - View learning progress
    progress_parser = subparsers.add_parser(
        "progress",
        help="View your learning progress",
    )
    progress_parser.add_argument(
        "--course",
        default=None,
        help="Show progress for a specific course",
    )

    # stats - Learning statistics dashboard
    subparsers.add_parser(
        "stats",
        help="Show learning statistics dashboard",
    )

    # config - Configure AI provider and settings
    config_parser = subparsers.add_parser(
        "config",
        help="Configure LearnPilot settings",
    )
    config_parser.add_argument(
        "--set",
        nargs=2,
        metavar=("KEY", "VALUE"),
        action="append",
        help="Set a configuration value (e.g., --set ai.provider openai)",
    )
    config_parser.add_argument(
        "--get",
        metavar="KEY",
        help="Get a configuration value",
    )
    config_parser.add_argument(
        "--list",
        action="store_true",
        help="List all configuration values",
    )
    config_parser.add_argument(
        "--reset",
        action="store_true",
        help="Reset configuration to defaults",
    )

    # export - Export learning records
    export_parser = subparsers.add_parser(
        "export",
        help="Export learning records",
    )
    export_parser.add_argument(
        "--format",
        choices=["json", "csv"],
        default="json",
        help="Export format (default: json)",
    )
    export_parser.add_argument(
        "--output",
        default=None,
        help="Output file path (default: stdout)",
    )

    return parser


def cmd_start(args: argparse.Namespace, engine: LearningEngine, i18n: I18n) -> int:
    """Handle the 'start' command - begin interactive learning."""
    theme = Theme()
    course_id = args.course

    if course_id is None:
        engine.list_courses()
        course_id = input(theme.colored("\n" + i18n.t("prompt.select_course"), theme.Colors.CYAN))
        if not course_id.strip():
            print(i18n.t("msg.no_selection"))
            return 0

    return engine.start_course(course_id.strip())


def cmd_list(args: argparse.Namespace, engine: LearningEngine, i18n: I18n) -> int:
    """Handle the 'list' command - show available courses."""
    engine.list_courses()
    return 0


def cmd_course(args: argparse.Namespace, engine: LearningEngine, i18n: I18n) -> int:
    """Handle the 'course' command - enter a specific course."""
    return engine.start_course(args.name, chapter_id=args.chapter)


def cmd_challenge(args: argparse.Namespace, engine: LearningEngine, i18n: I18n) -> int:
    """Handle the 'challenge' command - random challenge mode."""
    return engine.start_challenge(
        language=args.language,
        difficulty=args.difficulty,
    )


def cmd_progress(args: argparse.Namespace, engine: LearningEngine, i18n: I18n) -> int:
    """Handle the 'progress' command - show learning progress."""
    engine.show_progress(course_id=args.course)
    return 0


def cmd_stats(args: argparse.Namespace, engine: LearningEngine, i18n: I18n) -> int:
    """Handle the 'stats' command - show statistics dashboard."""
    engine.show_stats()
    return 0


def cmd_config(args: argparse.Namespace, config_mgr: ConfigManager, i18n: I18n) -> int:
    """Handle the 'config' command - manage configuration."""
    theme = Theme()

    if args.reset:
        config_mgr.reset()
        print(theme.success(i18n.t("msg.config_reset")))
        return 0

    if args.list:
        config_mgr.show_all()
        return 0

    if args.get:
        value = config_mgr.get(args.get)
        key_display = theme.colored(args.get, theme.Colors.CYAN)
        print(f"{key_display} = {value}")
        return 0

    if args.set:
        for key, value in args.set:
            config_mgr.set(key, value)
            key_display = theme.colored(key, theme.Colors.CYAN)
            print(theme.success(f"{key_display} = {value}"))
        config_mgr.save()
        return 0

    # No sub-option provided, show interactive config
    config_mgr.show_all()
    return 0


def cmd_export(args: argparse.Namespace, engine: LearningEngine, i18n: I18n) -> int:
    """Handle the 'export' command - export learning records."""
    return engine.export_records(fmt=args.format, output_path=args.output)


def main(argv: Optional[list[str]] = None) -> int:
    """Main entry point for the CLI application."""
    parser = build_parser()
    args = parser.parse_args(argv)

    # Initialize configuration and i18n
    config_mgr = ConfigManager()
    if args.lang:
        config_mgr.set("general.language", args.lang)
        config_mgr.save()

    i18n = I18n(config_mgr.get("general.language", "zh"))

    # Handle no command case
    if args.command is None:
        parser.print_help()
        return 0

    # Initialize learning engine
    engine = LearningEngine(config_mgr=config_mgr, i18n=i18n)

    # Dispatch to appropriate handler
    dispatch = {
        "start": cmd_start,
        "list": cmd_list,
        "course": cmd_course,
        "challenge": cmd_challenge,
        "progress": cmd_progress,
        "stats": cmd_stats,
        "config": cmd_config,
        "export": cmd_export,
    }

    handler = dispatch.get(args.command)
    if handler is None:
        parser.print_help()
        return 1

    # Config command doesn't need engine
    if args.command == "config":
        return handler(args, config_mgr, i18n)

    return handler(args, engine, i18n)
