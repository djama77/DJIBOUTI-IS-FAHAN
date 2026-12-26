from abc import ABC, abstractmethod
from dataclasses import dataclass

@dataclass
class TranscriptionResult:
    text: str
    language: str
    provider: str
    confidence: float | None = None

class ASRProvider(ABC):
    name: str
    is_configured: bool = False

    @abstractmethod
    async def transcribe(self, audio: bytes, language: str) -> TranscriptionResult:
        """Transcrit un fichier audio après configuration d'un moteur réel."""
        raise NotImplementedError
