import streamlit as st
from lyrics_generator import generate_lyrics, text_to_audio
from prompt_template import generate_prompt

# Page config
st.set_page_config(page_title="AI Music Studio", page_icon="🎵", layout="wide")

# 🍎 Apple Music Style UI
st.markdown("""
<style>

/* Background */
[data-testid="stAppViewContainer"] {
    background-color: #0b0b0b;
    color: white;
}

/* Center content */
.block-container {
    padding-top: 2rem;
    max-width: 700px;
}

/* Title */
h1 {
    text-align: center;
    font-weight: 600;
    color: white;
}

/* Subtitle */
p {
    text-align: center;
    color: #aaa;
}

/* Inputs */
.stTextInput input {
    background-color: #1c1c1e !important;
    color: white !important;
    border-radius: 12px !important;
}

/* Dropdowns */
.stSelectbox div {
    background-color: #1c1c1e !important;
    color: white !important;
    border-radius: 12px !important;
}

/* Button */
.stButton > button {
    background: linear-gradient(90deg, #ff2d55, #ff375f);
    color: white;
    border-radius: 25px;
    height: 45px;
    width: 100%;
    font-size: 16px;
    border: none;
}

/* Lyrics box */
textarea {
    background-color: #1c1c1e !important;
    color: white !important;
    border-radius: 15px !important;
}

/* Audio player */
audio {
    margin-top: 20px;
    width: 100%;
}

/* Success box */
.stAlert {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# 🧠 Session state
if "lyrics" not in st.session_state:
    st.session_state.lyrics = ""
if "audio" not in st.session_state:
    st.session_state.audio = None

# Title
st.title("🎵 AI Music Studio")
st.markdown("Create beautiful songs with AI")

# Inputs (centered feel)
genre = st.selectbox("🎤 Genre", ["Pop", "Rap", "Sad", "Romantic"])
mood = st.selectbox("🎭 Mood", ["Happy", "Angry", "Heartbreak"])
style = st.selectbox("🔥 Style", ["Normal", "GenZ", "Poetic", "Rap"])
topic = st.text_input("📝 Topic (e.g. breakup, dreams, college life)")

# Button
if st.button("Generate Song 🎶"):

    if topic.strip() == "":
        st.warning("Please enter a topic!")
    else:
        with st.spinner("Creating your music... 🎧"):
            prompt = generate_prompt(genre, mood, topic, style)
            lyrics = generate_lyrics(prompt)

            # Save lyrics
            st.session_state.lyrics = lyrics

            # 🎧 Generate audio (shortened)
            short_lyrics = lyrics[:300]
            audio_file = text_to_audio(short_lyrics)

            with open(audio_file, "rb") as f:
                st.session_state.audio = f.read()

        st.success("Your song is ready 🎉")

# Output
if st.session_state.lyrics:
    st.text_area("🎶 Lyrics", st.session_state.lyrics, height=300)

    st.download_button(
        label="📥 Download Lyrics",
        data=st.session_state.lyrics,
        file_name="song.txt",
        mime="text/plain"
    )

if st.session_state.audio:
    st.audio(st.session_state.audio, format="audio/mp3")