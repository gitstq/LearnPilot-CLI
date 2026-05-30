"""
Local storage manager for LearnPilot CLI.

Provides a simple key-value store backed by JSON files
for persisting user data locally.
"""

import json
import os
import threading
from typing import Any, Optional


class Storage:
    """
    Simple key-value storage backed by JSON files.

    Thread-safe with lazy persistence. Data is automatically
    saved to disk when modified.
    """

    def __init__(self, storage_dir: str = "") -> None:
        """
        Initialize the storage manager.

        Args:
            storage_dir: Directory for storage files.
                        Defaults to ~/.learnpilot/data/.
        """
        if not storage_dir:
            home = os.path.expanduser("~")
            storage_dir = os.path.join(home, ".learnpilot", "data")

        self.storage_dir = storage_dir
        os.makedirs(storage_dir, exist_ok=True)

        self._cache: dict[str, dict[str, Any]] = {}
        self._lock = threading.Lock()

    def _get_file_path(self, namespace: str) -> str:
        """
        Get the file path for a namespace.

        Args:
            namespace: Storage namespace (used as filename).

        Returns:
            Absolute path to the storage file.
        """
        safe_name = "".join(
            c if c.isalnum() or c in ("-", "_") else "_"
            for c in namespace
        )
        return os.path.join(self.storage_dir, f"{safe_name}.json")

    def _load_namespace(self, namespace: str) -> dict[str, Any]:
        """
        Load a namespace from disk.

        Args:
            namespace: Storage namespace.

        Returns:
            Dictionary of key-value pairs.
        """
        if namespace in self._cache:
            return self._cache[namespace]

        file_path = self._get_file_path(namespace)
        if os.path.exists(file_path):
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self._cache[namespace] = data
                return data
            except (json.JSONDecodeError, OSError):
                pass

        self._cache[namespace] = {}
        return {}

    def _save_namespace(self, namespace: str) -> None:
        """
        Save a namespace to disk.

        Args:
            namespace: Storage namespace.
        """
        if namespace not in self._cache:
            return

        file_path = self._get_file_path(namespace)
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(self._cache[namespace], f, indent=2, ensure_ascii=False)
        except OSError:
            pass

    def get(
        self,
        namespace: str,
        key: str,
        default: Any = None,
    ) -> Any:
        """
        Get a value from storage.

        Args:
            namespace: Storage namespace.
            key: Key to retrieve.
            default: Default value if key is not found.

        Returns:
            Stored value, or default.
        """
        with self._lock:
            data = self._load_namespace(namespace)
            return data.get(key, default)

    def set(
        self,
        namespace: str,
        key: str,
        value: Any,
    ) -> None:
        """
        Set a value in storage.

        Args:
            namespace: Storage namespace.
            key: Key to set.
            value: Value to store.
        """
        with self._lock:
            data = self._load_namespace(namespace)
            data[key] = value
            self._save_namespace(namespace)

    def delete(self, namespace: str, key: str) -> bool:
        """
        Delete a key from storage.

        Args:
            namespace: Storage namespace.
            key: Key to delete.

        Returns:
            True if the key was found and deleted.
        """
        with self._lock:
            data = self._load_namespace(namespace)
            if key in data:
                del data[key]
                self._save_namespace(namespace)
                return True
            return False

    def get_all(self, namespace: str) -> dict[str, Any]:
        """
        Get all key-value pairs in a namespace.

        Args:
            namespace: Storage namespace.

        Returns:
            Dictionary of all key-value pairs.
        """
        with self._lock:
            return dict(self._load_namespace(namespace))

    def set_many(
        self,
        namespace: str,
        items: dict[str, Any],
    ) -> None:
        """
        Set multiple values at once.

        Args:
            namespace: Storage namespace.
            items: Dictionary of key-value pairs to set.
        """
        with self._lock:
            data = self._load_namespace(namespace)
            data.update(items)
            self._save_namespace(namespace)

    def clear_namespace(self, namespace: str) -> None:
        """
        Clear all data in a namespace.

        Args:
            namespace: Storage namespace.
        """
        with self._lock:
            self._cache[namespace] = {}
            self._save_namespace(namespace)

    def clear_all(self) -> None:
        """Clear all namespaces and delete storage files."""
        with self._lock:
            self._cache = {}
            for fname in os.listdir(self.storage_dir):
                if fname.endswith(".json"):
                    try:
                        os.remove(os.path.join(self.storage_dir, fname))
                    except OSError:
                        pass

    def list_namespaces(self) -> list[str]:
        """
        List all available namespaces.

        Returns:
            List of namespace names.
        """
        namespaces = []
        for fname in os.listdir(self.storage_dir):
            if fname.endswith(".json"):
                namespaces.append(fname[:-5])
        return sorted(namespaces)

    def namespace_size(self, namespace: str) -> int:
        """
        Get the number of keys in a namespace.

        Args:
            namespace: Storage namespace.

        Returns:
            Number of keys.
        """
        with self._lock:
            data = self._load_namespace(namespace)
            return len(data)

    def export_namespace(self, namespace: str) -> Optional[dict]:
        """
        Export all data from a namespace.

        Args:
            namespace: Storage namespace.

        Returns:
            Dictionary of all data, or None if namespace doesn't exist.
        """
        with self._lock:
            data = self._load_namespace(namespace)
            return dict(data) if data else None
