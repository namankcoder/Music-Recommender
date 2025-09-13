import streamlit as st
from recommender import recommend

# ---------- Custom CSS ----------
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Raleway:wght@400;700&display=swap');

    .stApp {
        background-image: url('https://images.unsplash.com/photo-1453090927415-5f45085b65c0?fm=jpg&q=60&w=3000&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8NHx8bXVzaWMlMjBiYWNrZ3JvdW5kfGVufDB8fDB8fHww')
        background-repeat: no-repeat;
        background-position: center;
        font-family: 'Raleway', sans-serif;
        color: #ffffff;
    }

    .big-title {
        font-size: 3em;
        font-weight: 700;
        color: #ffffff;
        text-align: center;
        margin-bottom: 10px;
        text-shadow: 2px 2px 5px #000000;
    }

    input {
        background-color: rgba(255,255,255,0.9) !important;
        color: #000 !important;
        border: 2px solid #da70d6 !important;
        border-radius: 8px;
        padding: 10px;
    }

    div.stButton > button {
        background-color: #da70d6;
        color: white;
        border: none;
        padding: 10px 20px;
        border-radius: 8px;
        font-size: 16px;
        font-weight: bold;
    }

    .song-box {
        background-color: rgba(0, 0, 0, 0.6);
        padding: 12px;
        border-radius: 10px;
        margin-bottom: 12px;
        border-left: 6px solid #da70d6;
        font-size: 17px;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# ---------- App Content ----------
st.markdown('<div class="big-title">🎤 Lyrics-Based Music Recommender</div>', unsafe_allow_html=True)

song_input = st.text_input("🎧 Enter a song name")

if st.button("💜 Recommend"):
    recommendations = recommend(song_input)
    st.write("### 🎶 Your Recommendations:")
    for song in recommendations:
        st.markdown(f'<div class="song-box">🎵 {song}</div>', unsafe_allow_html=True)
