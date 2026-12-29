
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load environment variables from .env
load_dotenv()


# Gemini model
MODEL_NAME = "gemini-3.5-flash-lite"


def transcribe_audio(audio_bytes, mime_type="audio/wav"):
    """
    Convert recorded interview audio into text using Gemini.
    Returns either a transcription or an error message.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return {
            "error": "Gemini API key not found. Please check your .env file."
        }

    if not audio_bytes:
        return {
            "error": "No audio recording was provided."
        }

    try:
        # Create Gemini client with a 60-second timeout.
        client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(
                timeout=60000
            ),
        )

        # Use the actual audio format received from Streamlit.
        if not mime_type:
            mime_type = "audio/wav"

        audio_part = types.Part.from_bytes(
            data=audio_bytes,
            mime_type=mime_type,
        )

        # Request transcription from Gemini.
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=[
                "Transcribe the spoken words accurately. "
                "Return only the spoken words. "
                "Do not answer the speaker. "
                "Do not add explanations.",
                audio_part,
            ],
        )

        transcription = (response.text or "").strip()

        if not transcription:
            return {
                "error": (
                    "Gemini did not return any transcription. "
                    "Please record your answer again."
                )
            }

        return {
            "transcription": transcription
        }

    except Exception as error:
        return {
            "error": (
                f"Audio transcription failed: "
                f"{type(error).__name__}: {error}"
            )
        }
