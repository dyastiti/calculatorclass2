import streamlit as st

st.set_page_config(page_title="Simple Calculator", page_icon="🧮", layout="centered")

st.title("🧮 Simple Calculator")
st.write("Basic operations using Streamlit. Yes, very fancy for + - * /.")

# Input angka
col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input("First number", value=0.0, format="%.4f")

with col2:
    num2 = st.number_input("Second number", value=0.0, format="%.4f")

# Pilih operasi
operation = st.selectbox(
    "Select operation",
    ("Addition (+)", "Subtraction (-)", "Multiplication (*)", "Division (/)")
)

# Tombol hitung
if st.button("Calculate"):
    if operation.startswith("Addition"):
        result = num1 + num2
        symbol = "+"
    elif operation.startswith("Subtraction"):
        result = num1 - num2
        symbol = "-"
    elif operation.startswith("Multiplication"):
        result = num1 * num2
        symbol = "*"
    elif operation.startswith("Division"):
        if num2 == 0:
            st.error("Error: division by zero is not allowed.")
            result = None
            symbol = "/"
        else:
            result = num1 / num2
            symbol = "/"
    else:
        result = None
        symbol = "?"

    if result is not None:
        st.success(f"Result: {num1} {symbol} {num2} = {result}")
