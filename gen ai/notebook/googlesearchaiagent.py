from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
search=GoogleSerperAPIWrapper()
llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
agent=create_agent(
    model=llm,
    tools=[search.run],
    system_prompt="you are a llm model who can use tool to search the internet",
    checkpointer= InMemorySaver()
)
res = agent.invoke(
    {"messages": [{"role": "user", "content": "what was his fathers name "}]},
    {"configurable": {"thread_id": "1"}}
)
print(res["messages"][-1].content[0]["text"])