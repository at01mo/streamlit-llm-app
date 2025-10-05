import streamlit as st
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

load_dotenv()

st.sidebar.title("LLMアプリ 説明")
st.sidebar.markdown("""
このアプリは、専門家になりきったChatBotがあなたの質問に答えてくれるサービスです。  
左下で専門家タイプを切り替え、質問内容を入力して送信ボタンを押してください。
""")

st.title("専門家LLMチャットアプリ")

experts = {
    "医者": "あなたは優秀な医師です。健康や医学に関する質問に専門的に回答してください。",
    "エンジニア": "あなたは優秀なソフトウェアエンジニアです。技術・プログラミングの質問に丁寧に回答してください。",
}

expert_type = st.radio("答えてほしい専門家を選んでください", list(experts.keys()))
user_input = st.text_area("知りたいこと・質問を入力してください")

def get_expert_answer(prompt, expert_type):
    api_key = os.getenv("OPENAI_API_KEY")
    llm = ChatOpenAI(
        openai_api_key=api_key,
        model_name="gpt-3.5-turbo",
    )
    messages = [
        SystemMessage(content=experts[expert_type]),
        HumanMessage(content=prompt)
    ]
    return llm(messages).content

if st.button("質問を送信"):
    if user_input:
        with st.spinner("専門家が考え中..."):
            answer = get_expert_answer(user_input, expert_type)
        st.markdown("**回答結果:**")
        st.write(answer)
    else:
        st.warning("質問内容を入力してください。")
