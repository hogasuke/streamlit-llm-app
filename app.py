# OpenAI APIキーの読み込み
from dotenv import load_dotenv
load_dotenv()

# OpenAI APIキーの設定
import os
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

import streamlit as st

st.title("専門家への質問・要望LLMアプリ")

# 質問の入力フォーム
input_message = st.text_input(label="質問や要望をテキストで入力してください。")

st.divider()

# 専門家の選択
selected_expert = st.radio(
    "相談する専門家を選択してください。",
    ["調理師", "生成AIエンジニア"]
)

st.divider()

# llmの関数の定義
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

def get_response(input_message, selected_expert):
    messages = [
        SystemMessage(content=f"""
                      You are a helpful assistant specialized in {selected_expert}. 
                      If the question is not related to your area of expertise ({selected_expert}), please respond politely that this is outside your area of expertise and suggest that the user select a more appropriate expert or ask a question related to {selected_expert}. 
                      Please respond in Japanese.
                      """),
        HumanMessage(content=input_message) 
    ]
    result = llm(messages)
    return result.content


if st.button("質問開始"):
    st.divider()

    if selected_expert:
        if input_message:
            response = get_response(input_message, selected_expert)
            st.subheader(f"{selected_expert}からの回答:")
            st.write(response)

        else:
            st.error("質問のテキストを入力してから「質問開始」ボタンを押してください。")