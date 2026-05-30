"""
Abstract base class for AI providers.

Defines the interface that all AI providers must implement.
Supports streaming and non-streaming generation modes.
"""

import json
from abc import ABC, abstractmethod
from typing import Generator, Optional


class Provider(ABC):
    """
    Abstract base class for AI providers.

    All AI providers must implement the generate() method.
    Providers may optionally support streaming via generate_stream().
    """

    def __init__(
        self,
        api_key: str = "",
        model: str = "",
        timeout: float = 30.0,
    ) -> None:
        """
        Initialize the provider.

        Args:
            api_key: API key for authentication.
            model: Model identifier to use.
            timeout: Request timeout in seconds.
        """
        self.api_key = api_key
        self.model = model
        self.timeout = timeout

    @abstractmethod
    def generate(
        self,
        prompt: str,
        max_tokens: int = 1024,
        temperature: float = 0.7,
    ) -> Optional[str]:
        """
        Generate a response from the AI model.

        Args:
            prompt: The input prompt.
            max_tokens: Maximum tokens to generate.
            temperature: Sampling temperature (0.0-1.0).

        Returns:
            Generated text, or None if generation fails.
        """
        ...

    def generate_stream(
        self,
        prompt: str,
        max_tokens: int = 1024,
        temperature: float = 0.7,
    ) -> Generator[str, None, None]:
        """
        Generate a streaming response from the AI model.

        Args:
            prompt: The input prompt.
            max_tokens: Maximum tokens to generate.
            temperature: Sampling temperature (0.0-1.0).

        Yields:
            Chunks of generated text.
        """
        # Default implementation falls back to non-streaming
        result = self.generate(prompt, max_tokens, temperature)
        if result:
            yield result

    def is_available(self) -> bool:
        """
        Check if the provider is available and configured.

        Returns:
            True if the provider can be used.
        """
        return bool(self.api_key)

    def _build_messages_payload(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
    ) -> list[dict]:
        """
        Build a messages payload for chat completion APIs.

        Args:
            prompt: The user prompt.
            system_prompt: Optional system prompt.

        Returns:
            List of message dictionaries.
        """
        messages = []
        if system_prompt:
            messages.append({
                "role": "system",
                "content": system_prompt,
            })
        messages.append({
            "role": "user",
            "content": prompt,
        })
        return messages

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(model={self.model!r})"
