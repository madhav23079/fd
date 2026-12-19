from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate



#       DYNAMIC PROMPTING AND CHAINING 
load_dotenv

ai=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
answer=ai.invoke("how are you")
prompt=ChatPromptTemplate.from_messages([{"role":"system",
         "content":"you are a {language} expert and transalate"},
        {"role":"user",
         "content":"{question}"}])
# final_prompt= prompt.format_messages(language= "urdu",
#                                      question="MADHAV")
# question= ai.invoke(final_prompt)

# print(question.content)

#CHAINING IN LANGCHAIN

finalprompt=prompt.invoke({"language":"bojpuri","question":answer.content})
translate=ai.invoke(finalprompt)
print(translate.content)