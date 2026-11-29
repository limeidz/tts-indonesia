import asyncio
import re
import tempfile
from pathlib import Path

import edge_tts
import streamlit as st

VOICE = "id-ID-ArdiNeural"

st.set_page_config(page_title="Narasi TTS Indonesia", page_icon="🎙️")
st.title("🎙️ Narasi TTS Indonesia")
st.caption("Suara pria Indonesia · tempo sedang · hasil MP3")

narasi = st.text_area(
    "Teks narasi",
    height=320,
    placeholder="Tempel atau ketik narasi di sini…",
)

# Nilai positif mempercepat suara. Sesuaikan setelah mencoba hasilnya.
laju = st.slider("Laju bicara", min_value=0, max_value=30, value=18, step=1)
nama_file = st.text_input("Nama file", value="narasi.mp3")

def rapikan_jeda(teks: str) -> str:
    # Sisipkan jeda singkat saat kalimat solusi “Jadi” mengikuti “Tapi”.
    teks = re.sub(
        r'([.!?])\s+(Jadi\b)',
        r'\1 … \2',
        teks,
        flags=re.IGNORECASE,
    )
    return teks.strip()

async def buat_mp3(teks: str, lokasi: str, rate: str) -> None:
    tts = edge_tts.Communicate(
        text=teks,
        voice=VOICE,
        rate=rate,
        pitch="-5Hz",
    )
    await tts.save(lokasi)

if st.button("Buat MP3", type="primary", disabled=not narasi.strip()):
    teks = rapikan_jeda(narasi)
    rate = f"+{laju}%"

    with st.spinner("Sedang membuat audio…"):
        try:
            with tempfile.TemporaryDirectory() as folder:
                path_mp3 = Path(folder) / "narasi.mp3"
                asyncio.run(buat_mp3(teks, str(path_mp3), rate))
                audio = path_mp3.read_bytes()

            st.audio(audio, format="audio/mpeg")
            nama = nama_file.strip() or "narasi.mp3"
            if not nama.lower().endswith(".mp3"):
                nama += ".mp3"

            st.download_button(
                "Download MP3",
                data=audio,
                file_name=nama,
                mime="audio/mpeg",
            )
        except Exception as e:
            st.error(f"Gagal membuat audio: {e}")

pip install streamlit edge-tts
streamlit run app.py

