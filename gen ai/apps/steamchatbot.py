from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
import streamlit as st 
load_dotenv

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
search=GoogleSerperAPIWrapper
tools=search.run()
meomory=MemorySaver()
agent=create_agent(
    model=llm,
    tools=[tools],
    system_prompt="you are a tool name god who use internet to answer any thing that we want",
    checkpointer=meomory
)

st.subheader("AI SEARCH CHATBOT")
qes=st.chat_input("ask your question")
if qes:
    st.chat_message("USER").markdown(qes)
    