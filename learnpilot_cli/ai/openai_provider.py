"""
OpenAI-compatible AI provider.

Supports any OpenAI-compatible API, including:
- OpenAI API
- Azure OpenAI
- Local LLMs (Ollama, vLLM, etc.)
- Any OpenAI-compatible endpoint
"""

import json
import urllib.request
import urllib.error
from typing import Generator, Optional

from learnpilot_cli.ai.provider import Provider


class OpenAIProvider(Provider):
    """
    AI provider for OpenAI-compatible APIs.

    Works with the standard OpenAI chat completion endpoint
    and any compatible API (Ollama, vLLM, etc.).
    """

    DEFAULT_BASE_URL = "https://api.openai.com/v1"
    DEFAULT_MODEL = "gpt-4"

    def __init__(
        self,
        api_key: str = "",
        base_url: str = "",
        model: str = "",
        timeout: float = 30.0,
    ) -> None:
        """
        Initialize the OpenAI provider.

        Args:
            api_key: API key for authentication.
            base_url: Base URL for the API (defaults to OpenAI).
            model: Model identifier (defaults to gpt-4).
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
        Generate a response using the OpenAI chat completion API.

        Args:
            prompt: The input prompt.
            max_tokens: Maximum tokens to generate.
            temperature: Sampling temperature.

        Returns:
            Generated text, or None if the request fails.
        """
        if not self.is_available():
            return None

        url = f"{self.base_url}/chat/completions"
        messages = self._build_messages_payload(
            prompt,
            system_prompt="You are a helpful programming tutor. Be concise.",
        )

        payload = json.dumps({
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
        }).encode("utf-8")

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
        }

        req = urllib.request.Request(url, data=payload, headers=headers, method="POST")

        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                choices = data.get("choices", [])
                if choices:
                    return choices[0].get("message", {}).get("content", "")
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
        Generate a streaming response using the OpenAI API.

        Args:
            prompt: The input prompt.
            max_tokens: Maximum tokens to generate.
            temperature: Sampling temperature.

        Yields:
            Chunks of generated text.
        """
        if not self.is_available():
            return

        url = f"{self.base_url}/chat/completions"
        messages = self._build_messages_payload(
            prompt,
            system_prompt="You are a helpful programming tutor. Be concise.",
        )

        payload = json.dumps({
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "stream": True,
        }).encode("utf-8")

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
        }

        req = urllib.request.Request(url, data=payload, headers=headers, method="POST")

        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                for line in resp:
                    line_str = line.decode("utf-8").strip()
                    if not line_str or not line_str.startswith("data: "):
                        continue
                    data_str = line_str[6:]
                    if data_str == "[DONE]":
                        break
                    try:
                        chunk = json.loads(data_str)
                        delta = chunk.get("choices", [{}])[0].get("delta", {})
                        content = delta.get("content", "")
                        if content:
                            yield content
                    except json.JSONDecodeError:
                        continue
        except (urllib.error.URLError, OSError):
            return

    def is_available(self) -> bool:
        """Check if the OpenAI provider is available."""
        # For local LLMs (Ollama), api_key might not be needed
        if "localhost" in self.base_url or "127.0.0.1" in self.base_url:
            return True
        return bool(self.api_key)
