import streamlit as st
from ai_engine import transcribe_audio, search_with_gemini, parse_response

st.set_page_config(page_title="Voice Based Intelligent Search System", page_icon="🎙️")

st.title("🎙️ Voice Based Toxic Comment Analyser")
st.markdown("Speak or type a comment — Gemini will classify it as **Toxic** or **Not Toxic**")

if "history" not in st.session_state:
    st.session_state.history = []

# --- Input Section ---
st.markdown("### Input Your Query")

tab1, tab2 = st.tabs(["🎤 Audio Upload", "⌨️ Type Query"])

query = ""

with tab1:
    audio_file = st.file_uploader(
        "Upload an audio file (WAV, AIFF, or Opus)", type=["wav", "aiff", "aif", "opus", "ogg", "mp3", "m4a", "flac"]
    )
    if audio_file:
        st.audio(audio_file)
        if st.button("Transcribe Audio"):
            with st.spinner("Transcribing..."):
                text, err = transcribe_audio(audio_file)
            if err:
                st.error(err)
            else:
                st.session_state["transcribed"] = text
                st.success(f"Detected Query: **{text}**")

    if "transcribed" in st.session_state:
        query = st.session_state["transcribed"]

with tab2:
    typed = st.text_input("Enter your search query:", placeholder="e.g. What is machine learning?")
    if typed:
        query = typed

# --- Search Button ---
st.markdown("---")
if st.button("🔍 Analyse", use_container_width=True):
    if not query.strip():
        st.warning("Please provide a comment via audio or text input.")
    else:
        with st.spinner("Analysing..."):
            raw, err = search_with_gemini(query)

        if err:
            st.error(err)
        else:
            parsed = parse_response(raw)
            verdict = parsed["verdict"]
            reason = parsed["reason"]
            language = parsed["language"]

            st.session_state.history.append({"text": query, "verdict": verdict, "reason": reason, "language": language})

            st.markdown("## Result")
            st.markdown(f"**Comment:** {query}")
            if language:
                st.caption(f"Detected language: {language}")

            is_toxic = "toxic" in verdict.lower() and "not" not in verdict.lower()
            if is_toxic:
                st.error(f"**Verdict: {verdict}**")
            else:
                st.success(f"**Verdict: {verdict}**")

            st.markdown(f"**Reason:** {reason}")

# --- History ---
if st.session_state.history:
    st.markdown("---")
    with st.expander("📜 Session History"):
        for i, item in enumerate(st.session_state.history, 1):
            st.markdown(f"**{i}.** {item['text']} → **{item['verdict']}** — {item['reason']}")

    if st.button("🗑️ Clear History"):
        st.session_state.history = []
        if "transcribed" in st.session_state:
            del st.session_state["transcribed"]
        st.rerun()
