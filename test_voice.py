
from modules.voice_interview import transcribe_audio

print("Voice transcription test started.")

file_path = input("Enter the path of a recorded WAV audio file: ")

try:
    with open(file_path, "rb") as audio_file:
        audio_bytes = audio_file.read()

    print("Audio loaded successfully.")
    print("Audio size:", len(audio_bytes), "bytes")
    print("Sending audio to Gemini...")

    result = transcribe_audio(audio_bytes, "audio/wav")

    print("\nGemini response:")
    print(result)

except Exception as error:
    print("\nTEST ERROR:")
    print(type(error).__name__, error)
