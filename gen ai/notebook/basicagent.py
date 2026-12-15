from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain.agents import create_agent


load_dotenv()
@tool
def sum_number(a:int,b:int):
    """"
    this will give sum of 2 numbers
    args
    a:int
    b:int
    """
    return a+b
@tool
def multiply_number(a:int,b:int):
    """"
        this will give sum of 2 numbers
        args
        a:int
        b:int
        """
    return a*b
llm= ChatGoogleGenerativeAI(model="gemini-2.5-flash")

agent=create_agent(
    model=llm,
    tools=[sum_number,multiply_number],
    system_prompt="you are math teacher,who always uses tools for calculation"
    
)
response = agent.invoke({"messages":[{"role":"user", "content":"What is 2 + 30 * 10 ?"}]})
print(response["messages"][-1].content)