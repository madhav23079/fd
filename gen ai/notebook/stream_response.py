from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash", streaming=True)
question=input("question:\n")
res=llm.stream(question)
for parts in res:
    print(parts.content,end="")