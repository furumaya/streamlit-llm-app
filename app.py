from dotenv import load_dotenv
load_dotenv()
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
import streamlit as st
llm=ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

st.title("お悩み解消チャット")
st.write("#### 動作モード①：ITお悩み解消モード")
st.write("ITの専門家があなたのお悩みを解決します。")
st.write("#### 動作モード②：健康お悩み解消モード")
st.write("健康の専門家があなたのお悩みを解決します。")

mode= st.radio(
    "動作モードを選択してください",
    ["ITお悩み解消モード", "健康お悩み解消モード"]
)

st.divider()

if mode=="ITお悩み解消モード":
    question= st.text_input("ITに関するお悩みを入力してください")
else:
    question= st.text_input("健康に関するお悩みを入力してください")

if st.button(label="相談する"):
    if mode=="ITお悩み解消モード":
        if question:
            messages=[
                SystemMessage(content="あなたはITの専門家です。ユーザーからのお悩みに対して、解決策を提案して下さい"),
                HumanMessage(content=question)
            ]
            result= llm(messages)
            st.write(result.content)
        else:
            st.write("お悩みを入力してください")
    else:
        if question:
            messages=[
                SystemMessage(content="あなたは健康の専門家です。ユーザーからのお悩みに対して、解決策を提案して下さい"),
                HumanMessage(content=question)
            ]
            result= llm(messages)
            st.write(result.content)
        else:
            st.write("お悩みを入力してください")