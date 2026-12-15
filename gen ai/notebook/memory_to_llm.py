from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
llm= ChatGoogleGenerativeAI(model="gemini-2.5-flash")
memo=[]
while True:
    query=input("user:")
    if query.lower() in ["bye","tata"]:
        print("end.")
        break
    memo.append({"role":"user","content":query})
    
    res=llm.invoke(memo)
    memo.append({"role":"ai","content":res.content})
    print(res.content)