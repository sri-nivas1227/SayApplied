from io import BytesIO

from openai import OpenAI

from config import settings

_client = OpenAI(api_key=settings.whisper_api_key) if settings.whisper_api_key else None


def transcribe_audio(audio_bytes: bytes, filename: str) -> str:
    if _client is None:
        raise RuntimeError("WHISPER_API_KEY is not configured")

    audio_file = BytesIO(audio_bytes)
    audio_file.name = filename

    result = _client.audio.transcriptions.create(
        model="gpt-4o-mini-transcribe",
        file=audio_file,
    )
    return result.text
