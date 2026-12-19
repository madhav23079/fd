from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent
import streamlit as st
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

llm= ChatGoogleGenerativeAI(model="gemini-2.5-flash",streaming=True)
search= GoogleSerperAPIWrapper()
tools=[search.run]
if "memory" not in st.session_state:
    st.session_state.memory=InMemorySaver()    
    st.session_state.history=[]
agent=create_agent(
    model=llm,
    tools=tools,
    checkpointer=st.session_state.memory,
    system_prompt="you are a llm tool who can search the internet"
)

st.subheader("CHATBOX WITH SEARCH POWER")

for message in st.session_state.history:
    role=message["role"]
    content=message["content"]
    st.chat_message(role).markdown(content)
    
ques=st.chat_input("ask anything")
if ques:
    st.chat_message("user").markdown(ques)
    res= agent.invoke({"messages":{"role":"user","content":ques}},
                  {"configurable":{"thread_id":"1"}})
    st.session_state.history.append({"role":"user","content":ques})

    ans = res["messages"][-1].content[0]["text"]
    st.chat_message("ai").markdown(ans)
    st.session_state.history.append({"role":"ai","content":ans})

