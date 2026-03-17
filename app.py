from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def my_output(query):
    try:
        response = model.generate_content(query)
        return response.text
    except Exception as e:
        return f"Error: {e}"

st.set_page_config(page_title="QUERY_BOT")
st.header("QUERY_BOT")

user_input = st.text_input("Input", key="input")
submit = st.button("Ask your query")

if submit and user_input:
    response = my_output(user_input)
    st.subheader("The Response is=")
    st.write(response)
