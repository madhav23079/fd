from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()


with open("mail.txt") as file:
    data=file.read()
    
llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
prompt=[{"role":"ai",
         "content":"you are a credit card fraud detector you are given a task to read text from the mail provided and tell us wheater the mail is smap or not "}
        ,{"role":"user",
          "content":data}]

ans=llm.invoke(prompt)
print(ans.content)