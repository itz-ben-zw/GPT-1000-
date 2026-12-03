"""Provider interface. Concrete backends must implement real inference."""

from abc import ABC, abstractmethod

from fable6.schemas import ChatRequest, ChatResponse


class ModelProvider(ABC):
    """Common interface for local or remote model backends."""

    @property
    @abstractmethod
    def model_id(self) -> str:
        """Return the exact configured model identifier."""

    @abstractmethod
    async def generate(self, request: ChatRequest) -> ChatResponse:
        """Generate a response using the configured model."""
