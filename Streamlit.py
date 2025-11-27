import streamlit as st
import math

# Judul aplikasi
st.title("Kalkulator Segitiga")
st.write("Aplikasi ini menghitung **Luas** dan **Keliling** Segitiga.")

# Pilihan menu
menu = st.selectbox("Pilih perhitungan:", ["Luas Segitiga", "Keliling Segitiga"])

# -------------------- LUAS --------------------
if menu == "Luas Segitiga":
    st.subheader("Hitung Luas Segitiga")
    
    alas = st.number_input("Masukkan Alas", min_value=0.0, step=1.0)
    tinggi = st.number_input("Masukkan Tinggi", min_value=0.0, step=1.0)

    if st.button("Hitung Luas"):
        luas = 0.5 * alas * tinggi
        st.success(f"Luas Segitiga = {luas}")

# -------------------- KELILING --------------------
elif menu == "Keliling Segitiga":
    st.subheader("Hitung Keliling Segitiga")

    s1 = st.number_input("Sisi 1", min_value=0.0, step=1.0)
    s2 = st.number_input("Sisi 2", min_value=0.0, step=1.0)
    s3 = st.number_input("Sisi 3", min_value=0.0, step=1.0)

    if st.button("Hitung Keliling"):
        keliling = s1 + s2 + s3
        st.success(f"Keliling Segitiga = {keliling}")
