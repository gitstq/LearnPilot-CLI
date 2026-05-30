"""
Terminal theme and color management for LearnPilot CLI.

Uses ANSI escape codes for terminal coloring with support for
light/dark themes and code syntax highlighting.
"""

import os
import re
from dataclasses import dataclass
from typing import Optional


@dataclass
class Colors:
    """ANSI color code constants."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    UNDERLINE = "\033[4m"

    # Foreground colors
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    GRAY = "\033[90m"

    # Bright foreground colors
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"

    # Background colors
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"


# Syntax highlighting keywords by language
_KEYWORDS = {
    "python": {
        "keywords": [
            "def", "class", "import", "from", "return", "if", "else", "elif",
            "for", "while", "in", "not", "and", "or", "is", "None", "True",
            "False", "try", "except", "finally", "with", "as", "raise",
            "lambda", "yield", "pass", "break", "continue", "global",
            "assert", "del", "async", "await",
        ],
        "builtins": [
            "print", "len", "range", "int", "str", "float", "list", "dict",
            "set", "tuple", "bool", "type", "input", "open", "super", "self",
            "abs", "all", "any", "map", "filter", "sorted", "enumerate", "zip",
            "sum", "min", "max", "round", "isinstance",
        ],
        "string_prefixes": ["f'", 'f"', "'", '"', "'''", '"""'],
    },
    "javascript": {
        "keywords": [
            "const", "let", "var", "function", "return", "if", "else", "for",
            "while", "class", "new", "this", "import", "export", "from",
            "async", "await", "try", "catch", "throw", "typeof", "null",
            "undefined", "true", "false", "switch", "case", "break",
            "default", "continue", "of", "in",
        ],
        "builtins": [
            "console", "Math", "Array", "Object", "String", "Number",
            "Promise", "JSON", "Date", "Map", "Set",
        ],
        "string_prefixes": ["`", "'", '"'],
    },
    "go": {
        "keywords": [
            "func", "package", "import", "return", "if", "else", "for",
            "range", "var", "const", "type", "struct", "interface", "map",
            "chan", "go", "defer", "select", "switch", "case", "default",
            "break", "continue", "nil", "true", "false", "iota",
        ],
        "builtins": [
            "fmt", "println", "printf", "make", "len", "append", "panic",
            "recover", "close", "delete", "new", "copy", "error",
        ],
        "string_prefixes": ["`", "'", '"'],
    },
    "sql": {
        "keywords": [
            "SELECT", "FROM", "WHERE", "INSERT", "INTO", "VALUES", "UPDATE",
            "SET", "DELETE", "CREATE", "TABLE", "DROP", "ALTER", "ADD",
            "INDEX", "JOIN", "INNER", "LEFT", "RIGHT", "OUTER", "ON",
            "AND", "OR", "NOT", "IN", "LIKE", "BETWEEN", "IS", "NULL",
            "ORDER", "BY", "GROUP", "HAVING", "LIMIT", "OFFSET", "AS",
            "DISTINCT", "UNION", "ALL", "EXISTS", "CASE", "WHEN", "THEN",
            "ELSE", "END", "COUNT", "SUM", "AVG", "MIN", "MAX",
            "PRIMARY", "KEY", "FOREIGN", "REFERENCES", "CONSTRAINT",
            "INTEGER", "TEXT", "REAL", "BOOLEAN", "VARCHAR",
        ],
        "builtins": [],
        "string_prefixes": ["'"],
    },
}


class Theme:
    """
    Terminal theme manager with ANSI color support.

    Provides methods for colored output, code highlighting,
    and theme switching between light and dark modes.
    """

    def __init__(self, config=None) -> None:
        """
        Initialize the theme.

        Args:
            config: Optional ConfigManager for theme settings.
        """
        self.Colors = Colors
        self._no_color = os.environ.get("NO_COLOR", "") != ""
        self._supports_color = self._detect_color_support()

        if self._no_color:
            self._supports_color = False

        # Theme mode
        self.dark_mode = True
        if config:
            theme_setting = config.get("theme.mode", "dark")
            self.dark_mode = theme_setting != "light"

    def _detect_color_support(self) -> bool:
        """Detect if the terminal supports ANSI colors."""
        # Check for common terminals
        term = os.environ.get("TERM", "")
        if term in ("dumb", "unknown"):
            return False
        # Check if running in a CI environment
        if os.environ.get("CI", "") or os.environ.get("GITHUB_ACTIONS", ""):
            return False
        # Most modern terminals support color
        return True

    def colored(
        self,
        text: str,
        color: str,
        bold: bool = False,
    ) -> str:
        """
        Apply color to text.

        Args:
            text: The text to color.
            color: ANSI color code.
            bold: Whether to apply bold styling.

        Returns:
            Colored text string, or plain text if colors are disabled.
        """
        if not self._supports_color:
            return text

        parts = []
        if bold:
            parts.append(self.Colors.BOLD)
        parts.append(color)
        parts.append(text)
        parts.append(self.Colors.RESET)

        return "".join(parts)

    def success(self, text: str) -> str:
        """Return text colored as success (green)."""
        return self.colored(text, self.Colors.BRIGHT_GREEN)

    def error(self, text: str) -> str:
        """Return text colored as error (red)."""
        return self.colored(text, self.Colors.BRIGHT_RED)

    def warning(self, text: str) -> str:
        """Return text colored as warning (yellow)."""
        return self.colored(text, self.Colors.BRIGHT_YELLOW)

    def info(self, text: str) -> str:
        """Return text colored as info (cyan)."""
        return self.colored(text, self.Colors.BRIGHT_CYAN)

    def dim(self, text: str) -> str:
        """Return dimmed text."""
        return self.colored(text, self.Colors.GRAY)

    def bold(self, text: str) -> str:
        """Return bold text."""
        return self.colored(text, self.Colors.WHITE, bold=True)

    def highlight_code(self, line: str, language: str = "python") -> str:
        """
        Apply simple syntax highlighting to a line of code.

        Args:
            line: The line of code to highlight.
            language: Programming language for keyword detection.

        Returns:
            Highlighted line with ANSI color codes.
        """
        if not self._supports_color:
            return line

        lang_data = _KEYWORDS.get(language, _KEYWORDS.get("python", {}))
        keywords = lang_data.get("keywords", [])
        builtins = lang_data.get("builtins", [])

        # Highlight strings first (simple approach)
        result = self._highlight_strings(line)

        # Highlight comments
        if language == "python" and "#" in result:
            idx = result.index("#")
            result = (
                result[:idx]
                + self.colored(result[idx:], self.Colors.BRIGHT_GREEN)
            )
            return result
        if language in ("javascript", "go") and "//" in result:
            idx = result.index("//")
            result = (
                result[:idx]
                + self.colored(result[idx:], self.Colors.BRIGHT_GREEN)
            )
            return result
        if language == "sql" and "--" in result:
            idx = result.index("--")
            result = (
                result[:idx]
                + self.colored(result[idx:], self.Colors.BRIGHT_GREEN)
            )
            return result

        # Highlight keywords
        for kw in keywords:
            if language == "sql":
                pattern = rf"\b({re.escape(kw)})\b"
            else:
                pattern = rf"\b({re.escape(kw)})\b"
            result = re.sub(
                pattern,
                lambda m: self.colored(m.group(1), self.Colors.BRIGHT_BLUE),
                result,
            )

        # Highlight builtins
        for bi in builtins:
            pattern = rf"\b({re.escape(bi)})\b"
            result = re.sub(
                pattern,
                lambda m: self.colored(m.group(1), self.Colors.BRIGHT_YELLOW),
                result,
            )

        return result

    def _highlight_strings(self, line: str) -> str:
        """Highlight string literals in a line."""
        # Simple string highlighting: find quoted sections
        patterns = [
            (r'f"[^"]*"', self.Colors.BRIGHT_RED),       # f-strings double
            (r"f'[^']*'", self.Colors.BRIGHT_RED),       # f-strings single
            (r'"[^"]*"', self.Colors.BRIGHT_RED),         # double quotes
            (r"'[^']*'", self.Colors.BRIGHT_RED),         # single quotes
            (r"`[^`]*`", self.Colors.BRIGHT_RED),         # backticks
        ]

        for pattern, color in patterns:
            line = re.sub(
                pattern,
                lambda m, c=color: self.colored(m.group(0), c),
                line,
            )

        return line

    def progress_bar(
        self,
        ratio: float,
        width: int = 30,
        filled_char: str = "\u2588",
        empty_char: str = "\u2591",
        prefix: str = "[",
        suffix: str = "]",
    ) -> str:
        """
        Create a colored progress bar string.

        Args:
            ratio: Fill ratio from 0.0 to 1.0.
            width: Total width of the bar in characters.
            filled_char: Character for filled portion.
            empty_char: Character for empty portion.
            prefix: String before the bar.
            suffix: String after the bar.

        Returns:
            Formatted progress bar string.
        """
        ratio = max(0.0, min(1.0, ratio))
        filled = int(width * ratio)
        empty = width - filled

        if self._supports_color:
            # Color gradient: red -> yellow -> green
            if ratio < 0.5:
                color = self.Colors.BRIGHT_YELLOW
            else:
                color = self.Colors.BRIGHT_GREEN

            bar = (
                prefix
                + self.colored(filled_char * filled, color)
                + self.colored(empty_char * empty, self.Colors.GRAY)
                + suffix
            )
        else:
            bar = prefix + filled_char * filled + empty_char * empty + suffix

        return bar

    def horizontal_line(self, char: str = "-", width: int = 60) -> str:
        """Create a horizontal line."""
        return char * width

    def banner(self, text: str, width: int = 60) -> str:
        """
        Create a centered text banner.

        Args:
            text: The text to center.
            width: Total width of the banner.

        Returns:
            Formatted banner string.
        """
        padding = max(0, (width - len(text)) // 2)
        return " " * padding + text

    def clear_screen(self) -> str:
        """Return ANSI escape sequence to clear the screen."""
        if self._supports_color:
            return "\033[2J\033[H"
        return ""

    def move_cursor(self, x: int = 0, y: int = 0) -> str:
        """Return ANSI escape sequence to move the cursor."""
        if self._supports_color:
            return f"\033[{y};{x}H"
        return ""
