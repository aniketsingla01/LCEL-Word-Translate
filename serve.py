from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
import os
from langserve import add_routes
from dotenv import load_dotenv
load_dotenv()

groq_api_key = os.getenv('GROQ_API_KEY')
model = ChatGroq(model="openai/gpt-oss-120b", groq_api_key = groq_api_key)

system_template = """
    You are a translation engine.
    Translate the text EXACTLY into {language}.
    Do NOT answer questions.
    Do NOT explain.
    Do NOT add any new information.
    Only output the translated text.
"""

prompt_template = ChatPromptTemplate.from_messages([
    ('system', system_template),
    ('user', '{text}')
])

parser = StrOutputParser()
chain = prompt_template|model|parser

app = FastAPI(title='Langchain Server',
              description='A simple API server using Langchain runnable interfaces')

add_routes(
    app, chain, path='/chain'
)

if __name__ =="__main__":
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=8000)