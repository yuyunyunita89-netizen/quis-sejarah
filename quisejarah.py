import streamlit as st
import random

# Soal-soal quiz
soal = [
    {"soal": "Siapa yang memimpin pasukan Mongol?", 
     "option": ["Genghis Khan", "Alexander Agung", "Napoleon Bonaparte", "Julius Caesar"], 
     "jawaban": 0},
    
    {"soal": "Perang Dunia II terjadi pada tahun?", 
     "option": ["1939-1945", "1914-1918", "1945-1950", "1950-1955"], 
     "jawaban": 0},
    
    {"soal": "Siapa yang menemukan Amerika?", 
     "option": ["Christopher Columbus", "Vasco da Gama", "Ferdinand Magellan", "Amerigo Vespucci"], 
     "jawaban": 0}
]

st.title("🎯 Quiz Sejarah")

# Inisialisasi skor di session state
if "skor" not in st.session_state:
    st.session_state.skor = 0
if "nomor_soal" not in st.session_state:
    st.session_state.nomor_soal = 0
if "selesai" not in st.session_state:
    st.session_state.selesai = False

# Jalankan quiz
if not st.session_state.selesai:
    s = soal[st.session_state.nomor_soal]
    st.subheader(f"Soal {st.session_state.nomor_soal+1}")
    st.write(s["soal"])
    
    pilihan = st.radio("Pilih jawaban:", s["option"], key=f"q{st.session_state.nomor_soal}")
    
    if st.button("Kirim Jawaban"):
        if s["option"].index(pilihan) == s["jawaban"]:
            st.success("✅ Jawaban benar!")
            st.session_state.skor += 1
        else:
            st.error(f"❌ Salah. Jawaban benar adalah: {s['option'][s['jawaban']]}")
        
        # Lanjut soal berikutnya
        if st.session_state.nomor_soal < len(soal) - 1:
            st.session_state.nomor_soal += 1
        else:
            st.session_state.selesai = True
            st.experimental_rerun()

else:
    st.subheader("📊 Hasil Akhir")
    st.write(f"Skor kamu: **{st.session_state.skor} / {len(soal)}**")
    if st.button("Mulai Lagi"):
        st.session_state.skor = 0
        st.session_state.nomor_soal = 0
        st.session_state.selesai = False
        st.experimental_rerun()
