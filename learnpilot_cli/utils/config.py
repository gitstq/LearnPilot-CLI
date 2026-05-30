"""
Configuration manager for LearnPilot CLI.

Manages application configuration using JSON files with support for
nested keys, defaults, and environment variable overrides.
"""

import json
import os
from copy import deepcopy
from typing import Any, Optional


# Default configuration values
_DEFAULT_CONFIG: dict[str, Any] = {
    "general": {
        "language": "zh",
        "editor": "vim",
        "auto_save": True,
    },
    "theme": {
        "mode": "dark",
        "color": True,
    },
    "execution": {
        "timeout": 5.0,
        "max_output_size": 65536,
    },
    "learning": {
        "max_attempts": 10,
        "auto_hint_after": 3,
        "show_solution_after": 5,
    },
    "ai": {
        "provider": "",
        "openai_api_key": "",
        "openai_base_url": "https://api.openai.com/v1",
        "openai_model": "gpt-4",
        "anthropic_api_key": "",
        "anthropic_model": "claude-3-sonnet-20240229",
        "temperature": 0.7,
        "max_tokens": 1024,
    },
    "storage": {
        "progress_path": "",
        "data_dir": "",
    },
}


class ConfigManager:
    """
    Manages application configuration with JSON persistence.

    Supports nested key access (e.g., 'ai.provider'), default values,
    and environment variable overrides (LEARNPILOT_<SECTION>_<KEY>).
    """

    def __init__(self, config_path: str = "") -> None:
        """
        Initialize the configuration manager.

        Args:
            config_path: Path to the configuration file.
                        Defaults to ~/.learnpilot/config.json.
        """
        if not config_path:
            home = os.path.expanduser("~")
            lp_dir = os.path.join(home, ".learnpilot")
            os.makedirs(lp_dir, exist_ok=True)
            config_path = os.path.join(lp_dir, "config.json")

        self.config_path = config_path
        self._data: dict[str, Any] = {}
        self._load()

    def _load(self) -> None:
        """Load configuration from file, merging with defaults."""
        self._data = deepcopy(_DEFAULT_CONFIG)

        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    user_config = json.load(f)
                self._data = self._deep_merge(self._data, user_config)
            except (json.JSONDecodeError, OSError):
                pass

        # Apply environment variable overrides
        self._apply_env_overrides()

    def _deep_merge(
        self,
        base: dict,
        override: dict,
    ) -> dict:
        """
        Deep merge two dictionaries. Override values take precedence.

        Args:
            base: Base dictionary.
            override: Override dictionary.

        Returns:
            Merged dictionary.
        """
        result = deepcopy(base)
        for key, value in override.items():
            if (
                key in result
                and isinstance(result[key], dict)
                and isinstance(value, dict)
            ):
                result[key] = self._deep_merge(result[key], value)
            else:
                result[key] = deepcopy(value)
        return result

    def _apply_env_overrides(self) -> None:
        """Apply environment variable overrides to configuration."""
        prefix = "LEARNPILOT_"
        for key, value in os.environ.items():
            if key.startswith(prefix):
                config_key = key[len(prefix):].lower()
                parts = config_key.split("_", 1)
                if len(parts) == 2:
                    section, setting = parts
                    if section in self._data:
                        self._data[section][setting] = value
                elif len(parts) == 1:
                    self._data[parts[0]] = value

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get a configuration value using dot notation.

        Args:
            key: Configuration key in dot notation (e.g., 'ai.provider').
            default: Default value if key is not found.

        Returns:
            Configuration value, or default if not found.
        """
        parts = key.split(".")
        current = self._data

        for part in parts:
            if isinstance(current, dict) and part in current:
                current = current[part]
            else:
                return default

        return current

    def set(self, key: str, value: Any) -> None:
        """
        Set a configuration value using dot notation.

        Args:
            key: Configuration key in dot notation.
            value: Value to set.
        """
        parts = key.split(".")
        current = self._data

        for part in parts[:-1]:
            if part not in current or not isinstance(current[part], dict):
                current[part] = {}
            current = current[part]

        # Type conversion for known keys
        if isinstance(value, str):
            if value.lower() in ("true", "yes", "1"):
                value = True
            elif value.lower() in ("false", "no", "0"):
                value = False
            else:
                try:
                    value = float(value)
                    if value == int(value):
                        value = int(value)
                except ValueError:
                    pass

        current[parts[-1]] = value

    def save(self) -> None:
        """Save current configuration to file."""
        try:
            with open(self.config_path, "w", encoding="utf-8") as f:
                json.dump(self._data, f, indent=2, ensure_ascii=False)
        except OSError as exc:
            print(f"Warning: Could not save config: {exc}")

    def reset(self) -> None:
        """Reset configuration to defaults."""
        self._data = deepcopy(_DEFAULT_CONFIG)
        self.save()

    def show_all(self) -> None:
        """Print all configuration values in a readable format."""
        self._print_section(self._data, indent=0)

    def _print_section(
        self,
        data: dict,
        indent: int = 0,
    ) -> None:
        """Recursively print a configuration section."""
        prefix = "  " * indent
        for key, value in data.items():
            if isinstance(value, dict):
                print(f"{prefix}{key}:")
                self._print_section(value, indent + 1)
            else:
                # Mask sensitive values
                if any(s in key.lower() for s in ("key", "token", "secret", "password")):
                    display_value = "***" if value else "(not set)"
                else:
                    display_value = str(value) if value is not None else "(not set)"
                print(f"{prefix}  {key}: {display_value}")

    def get_section(self, section: str) -> dict:
        """
        Get an entire configuration section.

        Args:
            section: Section name.

        Returns:
            Section dictionary, or empty dict if not found.
        """
        return self._data.get(section, {})

    def has_key(self, key: str) -> bool:
        """
        Check if a configuration key exists.

        Args:
            key: Configuration key in dot notation.

        Returns:
            True if the key exists.
        """
        parts = key.split(".")
        current = self._data
        for part in parts:
            if isinstance(current, dict) and part in current:
                current = current[part]
            else:
                return False
        return True

    def remove(self, key: str) -> bool:
        """
        Remove a configuration key.

        Args:
            key: Configuration key in dot notation.

        Returns:
            True if the key was found and removed.
        """
        parts = key.split(".")
        current = self._data

        for part in parts[:-1]:
            if isinstance(current, dict) and part in current:
                current = current[part]
            else:
                return False

        if parts[-1] in current:
            del current[parts[-1]]
            return True
        return False

    def to_dict(self) -> dict:
        """Return a copy of the full configuration dictionary."""
        return deepcopy(self._data)
