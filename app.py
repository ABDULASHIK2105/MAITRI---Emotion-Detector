import streamlit as st
import base64
from logic import record_audio, transcribe_audio, analyze_sentiment, speak_output

st.set_page_config(page_title="MAITRI AI", page_icon="🎙️", layout="wide")

# ----- Title -----
st.markdown("""
<h1 style="text-align:center;color:#5A00F0;">🎙️ MAITRI — Offline Voice Emotion AI</h1>
<p style="text-align:center;font-size:18px;">
Speak → Detect Emotion → Hear AI Response (fully offline)
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# ----- CENTER LAYOUT -----
col1, col2, col3 = st.columns([1, 2, 1])
with col2:

    st.subheader("🔴 Step 1: Record Your Voice")
    if st.button("🎤 Start Recording (5 seconds)", use_container_width=True):

        audio_file, err = record_audio()

        if err:
            st.error(err)
        else:
            st.success("Voice Recorded Successfully!")

            st.subheader("🔎 Step 2: Transcribing...")
            text, err = transcribe_audio(audio_file)

            if err:
                st.error(err)
            else:
                st.info(f"**You said:** {text}")

                st.subheader("❤️ Step 3: Detecting Emotion...")
                emotion, confidence = analyze_sentiment(text)

                st.success(f"**Emotion:** {emotion.upper()} ({confidence})")

                st.progress(confidence)

                reply = f"I detected that your emotion is {emotion} with confidence {confidence}."

                st.subheader("🔊 Step 4: AI Speaking...")
                st.write(reply)

                speak_output(reply)
                st.balloons()
