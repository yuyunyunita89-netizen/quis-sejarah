import streamlit as st

# Soal-soal quiz (jawaban disimpan dalam index mulai 0)
soal = [
    {"soal": "Siapa yang memimpin pasukan Mongol?", 
     "option": ["Genghis Khan", "Alexander Agung", "Napoleon Bonaparte", "Julius Caesar"], 
     "jawaban": 0},
    
    {"soal": "Perang Dunia II terjadi pada tahun?", 
     "option": ["1939-1945", "1914-1918", "1945-1950", "1950-1955"], 
     "jawaban": 0},
    
    {"soal": "Siapa yang menemukan Amerika?", 
     "option": ["Christopher Columbus", "Vasco da Gama", "Ferdinand Magellan", "Amerigo Vespucci"], 
     "jawaban": 0},
]

# Inisialisasi skor di session_state
if "skor" not in st.session_state:
    st.session_state.skor = 0
if "index_soal" not in st.session_state:
    st.session_state.index_soal = 0

st.title("📚 Quiz Sejarah")

# Menampilkan soal
if st.session_state.index_soal < len(soal):
    s = soal[st.session_state.index_soal]
    st.subheader(f"Soal {st.session_state.index_soal + 1}")
    st.write(s["soal"])
    
    # Pilihan jawaban
    pilihan = st.radio("Pilih jawaban:", s["option"], index=None)
    
    # Tombol cek jawaban
    if st.button("Kirim Jawaban"):
        if pilihan:
            if s["option"].index(pilihan) == s["jawaban"]:
                st.success("✅ Jawaban benar!")
                st.session_state.skor += 1
            else:
                st.error(f"❌ Jawaban salah. Yang ben
