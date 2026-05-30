"""
Anthropic AI provider.

Supports the Anthropic Messages API for Claude models.
"""

import json
import urllib.request
import urllib.error
from typing import Generator, Optional

from learnpilot_cli.ai.provider import Provider


class AnthropicProvider(Provider):
    """
    AI provider for the Anthropic Messages API.

    Works with Claude models (claude-3-sonnet, claude-3-opus, etc.).
    """

    DEFAULT_BASE_URL = "https://api.anthropic.com/v1"
    DEFAULT_MODEL = "claude-3-sonnet-20240229"
    ANTHROPIC_VERSION = "2023-06-01"

    def __init__(
        self,
        api_key: str = "",
        base_url: str = "",
        model: str = "",
        timeout: float = 30.0,
    ) -> None:
        """
        Initialize the Anthropic provider.

        Args:
            api_key: Anthropic API key.
            base_url: Base URL (defaults to Anthropic API).
            model: Model identifier.
            timeout: Request timeout in seconds.
        """
        super().__init__(api_key=api_key, model=model or self.DEFAULT_MODEL, timeout=timeout)
        self.base_url = (base_url or self.DEFAULT_BASE_URL).rstrip("/")

    def generate(
        self,
        prompt: str,
        max_tokens: int = 1024,
        temperature: float = 0.7,
    ) -> Optional[str]:
        """
        Generate a response using the Anthropic Messages API.

        Args:
            prompt: The input prompt.
            max_tokens: Maximum tokens to generate.
            temperature: Sampling temperature.

        Returns:
            Generated text, or None if the request fails.
        """
        if not self.is_available():
            return None

        url = f"{self.base_url}/messages"

        payload = json.dumps({
            "model": self.model,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "system": "You are a helpful programming tutor. Be concise.",
            "messages": [
                {"role": "user", "content": prompt},
            ],
        }).encode("utf-8")

        headers = {
            "Content-Type": "application/json",
            "x-api-key": self.api_key,
            "anthropic-version": self.ANTHROPIC_VERSION,
        }

        req = urllib.request.Request(url, data=payload, headers=headers, method="POST")

        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                content_blocks = data.get("content", [])
                if content_blocks:
                    return content_blocks[0].get("text", "")
                return None
        except (urllib.error.URLError, urllib.error.HTTPError, json.JSONDecodeError, OSError):
            return None

    def generate_stream(
        self,
        prompt: str,
        max_tokens: int = 1024,
        temperature: float = 0.7,
    ) -> Generator[str, None, None]:
        """
        Generate a streaming response using the Anthropic Messages API.

        Args:
            prompt: The input prompt.
            max_tokens: Maximum tokens to generate.
            temperature: Sampling temperature.

        Yields:
            Chunks of generated text.
        """
        if not self.is_available():
            return

        url = f"{self.base_url}/messages"

        payload = json.dumps({
            "model": self.model,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "system": "You are a helpful programming tutor. Be concise.",
            "messages": [
                {"role": "user", "content": prompt},
            ],
            "stream": True,
        }).encode("utf-8")

        headers = {
            "Content-Type": "application/json",
            "x-api-key": self.api_key,
            "anthropic-version": self.ANTHROPIC_VERSION,
        }

        req = urllib.request.Request(url, data=payload, headers=headers, method="POST")

        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                for line in resp:
                    line_str = line.decode("utf-8").strip()
                    if not line_str or not line_str.startswith("data: "):
                        continue
                    data_str = line_str[6:]
                    try:
                        chunk = json.loads(data_str)
                        event_type = chunk.get("type", "")

                        if event_type == "content_block_delta":
                            delta = chunk.get("delta", {})
                            text = delta.get("text", "")
                            if text:
                                yield text
                    except json.JSONDecodeError:
                        continue
        except (urllib.error.URLError, OSError):
            return

    def is_available(self) -> bool:
        """Check if the Anthropic provider is available."""
        return bool(self.api_key)
