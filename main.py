# from dotenv import load_dotenv
# load_dotenv()
import os
from langchain_openai import ChatOpenAI

import streamlit as st

llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL"),
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE_URL"),
)   
chat_model = llm

st.title("인공지능 시인")

content = st.text_input("시의 주제를 제시해주세요.")

if st.button("시 작성 요청하기"):
    with st.spinner("시작성 중...", show_time=True):
        result = llm.predict(content + "에 대한 시를 써줘")
        st.write(result)

