
from modules.voice_interview import transcribe_audio
import streamlit as st

st.title("Voice Transcription Test")

audio = st.audio_input("Record a test answer")

if audio is not None:

    st.audio(audio)

    if st.button("Convert Speech to Text"):

        with st.spinner("Converting audio..."):

            result = transcribe_audio(
                audio.getvalue(),
                audio.type,
            )

        st.write("Complete Gemini response:")
        st.json(result)

        if result.get("transcription"):
            st.success("Transcription received!")
            st.text_area(
                "Converted Text",
                value=result["transcription"],
                height=150,
            )

        else:
            st.error(
                result.get("error", "No transcription received.")
            )
