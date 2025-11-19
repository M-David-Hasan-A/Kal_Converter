import streamlit as st

def tentukan_nilai(nilai):
    """Fungsi untuk menentukan dan mengembalikan predikat nilai."""
    
    # Cek nilai tidak valid (di luar rentang 0-100)
    if nilai > 100 or nilai < 0:
        return "Nilai Anda **TIDAK VALID** (di luar rentang 0-100)"
    # Cek Nilai A (85-100)
    elif nilai >= 85:
        return "Nilai Anda **A**"
    # Cek Nilai B (70-84.99...)
    elif nilai >= 70:
        return "Nilai Anda **B**"
    # Cek Nilai C (55-69.99...)
    elif nilai >= 55:
        return "Nilai Anda **C**"
    # Cek Nilai D (40-54.99...)
    elif nilai >= 40:
        return "Nilai Anda **D**"
    # Sisanya adalah Nilai E (0-39.99...)
    else:
        return "Nilai Anda **E**"

# Bagian utama aplikasi Streamlit
st.title("Aplikasi Konversi Nilai Otomatis")
st.markdown("Masukkan nilai Anda (0-100) untuk melihat predikatnya.")

# Widget input angka Streamlit
# Menggunakan st.number_input untuk input numerik
nilai_input = st.number_input(
    "Masukkan nilai:",
    min_value=0.0,
    max_value=100.0,
    value=75.0, # Nilai default
    step=0.01,
    format="%.2f"
)

# Tombol untuk memicu perhitungan
if st.button("Cek Predikat"):
    hasil = tentukan_nilai(nilai_input)
    st.success(f"**Hasil:** {hasil}")