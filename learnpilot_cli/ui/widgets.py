"""
Reusable UI widgets for LearnPilot CLI.

Provides table, progress bar, and other terminal UI components.
"""

from typing import Optional


class Widgets:
    """
    Collection of reusable terminal UI widgets.

    All widgets use the Theme class for consistent styling.
    """

    def __init__(self, theme) -> None:
        """
        Initialize widgets with a theme.

        Args:
            theme: Theme instance for styling.
        """
        self.theme = theme

    def table(
        self,
        headers: list[str],
        rows: list[list[str]],
        padding: int = 2,
    ) -> None:
        """
        Print a formatted table.

        Args:
            headers: Column header strings.
            rows: List of rows, each a list of cell strings.
            padding: Padding between columns.
        """
        if not headers:
            return

        # Calculate column widths
        col_widths = [len(h) for h in headers]
        for row in rows:
            for i, cell in enumerate(row):
                if i < len(col_widths):
                    col_widths[i] = max(col_widths[i], len(str(cell)))

        # Build separator line
        sep_parts = []
        for width in col_widths:
            sep_parts.append("-" * (width + padding * 2))
        separator = "+" + "+".join(sep_parts) + "+"

        # Print header
        print(separator)
        header_cells = []
        for i, h in enumerate(headers):
            header_cells.append(
                h.ljust(col_widths[i] + padding * 2)
            )
        print(
            "|"
            + "|".join(
                self.theme.colored(cell, self.theme.Colors.BRIGHT_CYAN)
                for cell in header_cells
            )
            + "|"
        )
        print(separator)

        # Print rows
        for row in rows:
            row_cells = []
            for i, cell in enumerate(row):
                if i < len(col_widths):
                    row_cells.append(
                        str(cell).ljust(col_widths[i] + padding * 2)
                    )
                else:
                    row_cells.append(str(cell).ljust(padding * 2))
            print("|" + "|".join(row_cells) + "|")

        print(separator)

    def progress_bar(
        self,
        ratio: float,
        width: int = 30,
        show_percent: bool = True,
    ) -> str:
        """
        Create and return a progress bar string.

        Args:
            ratio: Fill ratio from 0.0 to 1.0.
            width: Width of the bar in characters.
            show_percent: Whether to show percentage.

        Returns:
            Progress bar string.
        """
        bar = self.theme.progress_bar(ratio, width=width)
        if show_percent:
            bar += f" {ratio * 100:.0f}%"
        return bar

    def spinner(
        self,
        message: str = "Loading",
        frames: list[str] = None,
    ) -> str:
        """
        Return a spinner frame string.

        Args:
            message: Message to display next to spinner.
            frames: Custom spinner frames.

        Returns:
            Spinner frame string.
        """
        if frames is None:
            frames = ["|", "/", "-", "\\"]
        return f"{frames[0]} {message}"

    def confirm(self, prompt: str, default: bool = True) -> bool:
        """
        Display a yes/no confirmation prompt.

        Args:
            prompt: The question to ask.
            default: Default value if user presses Enter.

        Returns:
            True for yes, False for no.
        """
        hint = "Y/n" if default else "y/N"
        full_prompt = f"{prompt} ({hint}): "
        colored_prompt = self.theme.colored(
            full_prompt, self.theme.Colors.BRIGHT_YELLOW,
        )

        try:
            answer = input(colored_prompt).strip().lower()
        except (EOFError, KeyboardInterrupt):
            return default

        if not answer:
            return default
        return answer in ("y", "yes")

    def select(
        self,
        prompt: str,
        options: list[str],
        default: Optional[int] = None,
    ) -> int:
        """
        Display a selection prompt with numbered options.

        Args:
            prompt: The prompt message.
            options: List of option strings.
            default: Default selection index.

        Returns:
            Selected index (0-based).
        """
        print()
        print(self.theme.colored(prompt, self.theme.Colors.BRIGHT_CYAN))
        for i, option in enumerate(options):
            marker = ">" if i == default else " "
            print(f"  {marker} [{i + 1}] {option}")

        try:
            answer = input(
                self.theme.colored(
                    f"\n  Select [{default + 1 if default is not None else '1'}]: ",
                    self.theme.Colors.GREEN,
                )
            ).strip()
        except (EOFError, KeyboardInterrupt):
            return default if default is not None else 0

        if not answer:
            return default if default is not None else 0

        try:
            idx = int(answer) - 1
            if 0 <= idx < len(options):
                return idx
        except ValueError:
            pass

        return default if default is not None else 0

    def menu(
        self,
        title: str,
        options: list[tuple[str, str]],
    ) -> int:
        """
        Display a menu with key-value options.

        Args:
            title: Menu title.
            options: List of (key, description) tuples.

        Returns:
            Selected index (0-based).
        """
        print()
        print(self.theme.colored(
            f"  {title}",
            self.theme.Colors.BRIGHT_WHITE,
            bold=True,
        ))
        print(self.theme.colored(
            "  " + "-" * 40,
            self.theme.Colors.GRAY,
        ))

        for i, (key, desc) in enumerate(options):
            key_str = self.theme.colored(
                f"[{key}]", self.theme.Colors.BRIGHT_CYAN,
            )
            print(f"  {key_str} {desc}")

        try:
            answer = input(
                self.theme.colored("\n  Choice: ", self.theme.Colors.GREEN)
            ).strip()
        except (EOFError, KeyboardInterrupt):
            return 0

        for i, (key, _) in enumerate(options):
            if answer.lower() == key.lower():
                return i

        try:
            idx = int(answer) - 1
            if 0 <= idx < len(options):
                return idx
        except ValueError:
            pass

        return 0

    def key_value_list(
        self,
        items: list[tuple[str, str]],
        indent: int = 2,
    ) -> None:
        """
        Print a formatted key-value list.

        Args:
            items: List of (key, value) tuples.
            indent: Number of spaces to indent.
        """
        prefix = " " * indent
        max_key_len = max(len(k) for k, _ in items) if items else 0

        for key, value in items:
            key_padded = key.ljust(max_key_len + 1)
            key_colored = self.theme.colored(
                f"{prefix}{key_padded}", self.theme.Colors.BRIGHT_CYAN,
            )
            print(f"{key_colored}: {value}")

    def status_line(
        self,
        label: str,
        value: str,
        status: str = "ok",
    ) -> str:
        """
        Create a status line with an icon.

        Args:
            label: The label text.
            value: The value text.
            status: Status type ('ok', 'error', 'warning', 'info').

        Returns:
            Formatted status line string.
        """
        icons = {
            "ok": self.theme.success("[OK]"),
            "error": self.theme.error("[FAIL]"),
            "warning": self.theme.warning("[WARN]"),
            "info": self.theme.info("[INFO]"),
        }

        icon = icons.get(status, icons["ok"])
        return f"  {icon} {label}: {value}"

    def code_block(
        self,
        code: str,
        language: str = "python",
        max_lines: int = 20,
    ) -> None:
        """
        Print a syntax-highlighted code block.

        Args:
            code: The code to display.
            language: Programming language for highlighting.
            max_lines: Maximum number of lines to display.
        """
        lines = code.split("\n")[:max_lines]
        print(self.theme.colored(
            "  --- Code ---",
            self.theme.Colors.GRAY,
        ))
        for line in lines:
            highlighted = self.theme.highlight_code(line, language)
            print(f"  {highlighted}")
        if len(code.split("\n")) > max_lines:
            print(self.theme.dim(f"  ... ({len(code.split(chr(10))) - max_lines} more lines)"))
        print(self.theme.colored(
            "  --- End ---",
            self.theme.Colors.GRAY,
        ))
