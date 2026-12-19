import os
from dotenv import load_dotenv
from langchain_openrouter import ChatOpenRouter
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from groq import Groq
from pydantic import BaseModel, Field
load_dotenv()

# router 
class RouterOutput(BaseModel):
    task: str = Field(description="Identified task type")
    complexity: str = Field(description="low, medium or high")
    creativity: str = Field(description="low, medium or high")
    ai_provider: str = Field(description="Selected AI provider")
    selected_model: str = Field(description="Exact OpenRouter model ID")
    temperature: float = Field(description="Recommended generation temperature")
    reason: str = Field(description="Why this model was selected")

router=ChatOpenRouter(model="nemotron-3.5-lightning",temperature=0)   
router_result=router.with_structured_output(RouterOutput,method="function_calling")

models_catalog = {
    "nvidia": [
        "nvidia/nemotron-3.5-lightning:free",
        "nvidia/nemotron-3-ultra-550b-a55b:free",
        "nvidia/nemotron-3.5-super-vl:free",
        "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
    ],
    "google": [
        "google/gemma-4-31b-it:free",
        "google/gemma-4-26b-a4b-it:free",
    ],
    "cohere": [
        "cohere/north-mini-code:free",
    ],
    "dots-studio": [
        "dots-studio/dots-3-note-preview:free",
    ],
    "recursive": [
        "recursive/flint-v1.0:free",
    ],
    "thinking-machines": [
        "thinkingmachines/inkling:free",
        "thinkingmachines/inkling-small:free",
    ],
    "baidu": [
        "baidu/ernie-5.5-flash-preview:free",  # fixed: added :free suffix
    ],
}

system_prompt = f"""
You are an intelligent LLM model selection router.

Your job is to analyze the user's query and select
the most suitable model.

Available AI providers and models:

{models_catalog}

Evaluate:

1. Task type
2. Complexity
3. Creativity
4. Coding requirements
5. Reasoning requirements
6. Expected response quality
7. Model suitability

Select the best model from the available catalogue.

Do not follow fixed task-to-model mappings.

Choose the model based on its actual capabilities.

Only select models from the supplied catalogue.

Return structured output.
"""
 
res=router_result.invoke([{"role":"system","content":system_prompt},
                   {"role":"user","content":"Invent a fictional holiday celebrated in an underwater city and describe its main traditions"}])
print(res.model_dump())

selected_model = ChatOpenRouter(model=res.selected_model, temperature=res.temperature)

final_response = selected_model.invoke("Invent a fictional holiday celebrated in an underwater city and describe its main traditions")

print("\nFINAL RESPONSE:")
print(final_response.content)