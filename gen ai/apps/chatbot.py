from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash",streaming=True)
st.title("chatbot")
st.markdown("a gemini chatbot")
if "messages"  not in st.session_state:
    st.session_state.messages=[]
    
for messages in st.session_state.messages:
    role=messages["role"]
    content=messages["content"]
    st.chat_message(role).markdown(content)
query=st.chat_input("ask")
if query:
    st.session_state.messages.append({"role":"user","content":query})
    st.chat_message("user").markdown(query)
    ans=llm.stream(query)
    for chunk in ans:
        st.chat_message("ai").markdown(chunk.content)
        st.session_state.messages.append({"role":"ai","content":ans.content})
    