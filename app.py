import streamlit as st
import pandas as pd
from thefuzz import process

# Load database Excel
@st.cache_data
def load_data():
    df = pd.read_excel("qa.xlsx")
    return df

df = load_data()

# Fungsi pencarian fuzzy
def get_answer(user_input, df, threshold=70):
    questions = df["Pertanyaan"].tolist()
    best_match, score = process.extractOne(user_input.lower(), questions)
    if score >= threshold:
        return df.loc[df["Pertanyaan"] == best_match, "Jawaban"].values[0]
    else:
        return "Maaf, saya belum punya jawaban untuk itu."

# Streamlit UI
st.set_page_config(page_title="Chatbot Excel Fuzzy", page_icon="🤖")
st.title("🤖 Chatbot Sederhana (dengan Fuzzy Search)")

user_input = st.text_input("Ketik pesan:")

if st.button("Kirim"):
    if user_input.strip() != "":
        response = get_answer(user_input, df)
        st.markdown(f"**Bot:** {response}")
