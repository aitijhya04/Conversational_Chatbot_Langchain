LANGCHAIN_API_KEY = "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"
LANGCHAIN_PROJECT = "QnA-Chatbot"

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama

import streamlit as st
import os
from dotenv import load_dotenv

## langsmith tracking
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"]= LANGCHAIN_API_KEY

## prompt template

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Please respond to the user queries"),
        ("user", "Question:{question}")
    ]
)

## streamlit framework

st.title ('LLM Chatbot with Langchain and LLama3.2 API')
input_text = st.text_input("Seach the topic you want to know about")

llm = Ollama(model="llama3.2")
output_parser = StrOutputParser()

## chain

chain = prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({'question':input_text}))