import requests
import streamlit as st

def get_response(input_text, language):
    payload = {
        "input": {
            "language": language,
            "text": input_text
        }
    }

    response = requests.post(
        "http://127.0.0.1:8000/chain/invoke",
        json=payload
    )

    return response.json()

st.title("LLM Application Using LCEL")

language = st.selectbox("Select Language to Translate",
         ["French", "Spanish", "German", "Hindi", "Japanese","Italian", "Korean",
        "Portugese", "Russian", "Turkish"])

input_text = st.text_input("Enter the text you want to translate")

if input_text:
    result = get_response(input_text, language)
    st.write(result['output'])
