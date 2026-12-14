import streamlit as st
from groq import Groq

try:
    api_key = st.secrets["GROQ_API_KEY"].strip()
except Exception:
    api_key = None

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from Streamlit Secrets.")

client = Groq(api_key=api_key)


def ask_llm(prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content
