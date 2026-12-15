from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()

call=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
question=input("ask:")
answer=call.invoke(question)
print(answer.content)


# #   DAY 2
# prompt_1=[
#     ("system","you are a senior experienced Data Analyst"),
#     ("user","steps  to choose a graph or visual with a practical reasoning and expaination")
# ] #list of tuple are not standard 

# #list of dicitonary are the standard for the prompt
# prompt_2=[
#     {"role":"system",
#      "content":"you are a senior experienced Data Analyst"}
#     ,{"role":"user",
#      "content":"steps  to choose a graph or visual with a practical reasoning and expaination"}
    
# ]

# answer=call.invoke(prompt_1)
# answer_standard=call.invoke(prompt_2)
# print(answer.content)
# print(answer_standard.content)