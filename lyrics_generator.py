import streamlit as st
from groq import Groq

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

def generate_lyrics(prompt):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # ✅ updated model
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    return response.choices[0].message.content
from gtts import gTTS

def text_to_audio(text):
    tts = gTTS(text)
    tts.save("song.mp3")
    return "song.mp3"