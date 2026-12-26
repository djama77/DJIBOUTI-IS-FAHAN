from abc import ABC, abstractmethod
from dataclasses import dataclass

@dataclass
class TranscriptionResult:
    text: str
    language: str
    provider: str
    language_probability: float | None = None

class ASRProvider(ABC):
    name: str

    @property
    @abstractmethod
    def is_configured(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    async def transcribe(self, audio: bytes, language: str, content_type: str = "audio/wav") -> TranscriptionResult:
        """Transcrit un fichier audio après configuration d'un moteur réel."""
        raise NotImplementedError
