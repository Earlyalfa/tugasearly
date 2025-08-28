import streamlit as st

# 🎉 Judul aplikasi
st.set_page_config(page_title="Aplikasi Serbaguna", page_icon="🧮", layout="centered")
st.title("🧮 Aplikasi Serbaguna")
st.write("Tiga fitur dalam satu aplikasi: **Kalkulator**, **Konversi Suhu**, dan **Deret Fibonacci**")

# Sidebar menu
menu = st.sidebar.radio("📌 Pilih Fitur", ["Kalkulator", "Konversi Suhu", "Fibonacci"])

# ================= Kalkulator =================
if menu == "Kalkulator":
    st.header("➕ Kalkulator Sederhana")
    col1, col2 = st.columns(2)

    with col1:
        a = st.number_input("Masukkan angka pertama", value=0)
    with col2:
        b = st.number_input("Masukkan angka kedua", value=0)

    operator = st.selectbox("Pilih operator", ["+", "-", "*", "/"])

    if st.button("Hitung 🔍"):
        if operator == "+":
            result = a + b
        elif operator == "-":
            result = a - b
        elif operator == "*":
            result = a * b
        elif operator == "/":
            result = a / b if b != 0 else "❌ Error: Pembagian dengan nol!"
        st.success(f"Hasil: **{result}**")

# ================= Konversi Suhu =================
elif menu == "Konversi Suhu":
    st.header("🌡️ Konversi Suhu")

    suhu = st.number_input("Masukkan nilai suhu", value=0.0)
    col1, col2 = st.columns(2)
    with col1:
        satuan_asal = st.selectbox("Dari", ["Celcius", "Reamur", "Fahrenheit"])
    with col2:
        satuan_tujuan = st.selectbox("Ke", ["Celcius", "Reamur", "Fahrenheit"])

    if st.button("Konversi 🔄"):
        result = None
        if satuan_asal == satuan_tujuan:
            result = suhu
        else:
            if satuan_asal == "Celcius":
                if satuan_tujuan == "Reamur":
                    result = (4/5) * suhu
                elif satuan_tujuan == "Fahrenheit":
                    result = (9/5) * suhu + 32
            elif satuan_asal == "Reamur":
                if satuan_tujuan == "Celcius":
                    result = (5/4) * suhu
                elif satuan_tujuan == "Fahrenheit":
                    result = (9/4) * suhu + 32
            elif satuan_asal == "Fahrenheit":
                if satuan_tujuan == "Celcius":
                    result = (5/9) * (suhu - 32)
                elif satuan_tujuan == "Reamur":
                    result = (4/9) * (suhu - 32)

        st.success(f"Hasil: **{result:.2f} {satuan_tujuan}**")

# ================= Fibonacci =================
elif menu == "Fibonacci":
    st.header("🔢 Deret Fibonacci")
    n = st.number_input("Masukkan jumlah suku (n)", min_value=1, step=1)

    if st.button("Generate 🚀"):
        fib = [0, 1]
        for i in range(2, int(n)):
            fib.append(fib[-1] + fib[-2])
        st.write(f"Deret Fibonacci hingga {int(n)} suku:")
        st.success(fib[:int(n)])
