import os
from typing import Literal, Generator
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langchain_openrouter import ChatOpenRouter
from langchain_core.messages import HumanMessage, SystemMessage

# Load GROQ_API_KEY and OPENROUTER_API_KEY from .env
load_dotenv()

# ---------------------------------------------------------
# 1. DEFINE STRUCTURED ROUTER SCHEMA
# ---------------------------------------------------------
class RouteDecision(BaseModel):
    category: Literal["simple", "coding", "reasoning", "system_design", "creative"] = Field(
        description="The best category for the prompt."
    )
    confidence: float = Field(
        description="Confidence score between 0.0 and 1.0."
    )

# ---------------------------------------------------------
# 2. INITIALIZE ROUTER (GROQ) & WORKERS (GROQ + OPENROUTER)
# ---------------------------------------------------------
# Ultra-fast LPU router (~560+ tokens/sec, 14,400 free RPD)
classifier_llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
    max_retries=2
).with_structured_output(RouteDecision)

WORKERS = {
    # Instant responses handled directly on Groq
    "simple": ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.2,
        max_retries=2
    ),
    # Specialized OpenRouter free models
    "coding": ChatOpenRouter(
        model="cohere/north-mini-code:free",
        temperature=0.2,
        max_retries=2
    ),
    "reasoning": ChatOpenRouter(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        temperature=0.2,
        max_retries=2
    ),
    "system_design": ChatOpenRouter(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        temperature=0.1,
        max_retries=2
    ),
    "creative": ChatOpenRouter(
        model="nvidia/nemotron-3.5-super-vl:free",
        temperature=0.7,
        max_retries=2
    ),
    # High-speed fallback if OpenRouter is rate-limited
    "groq_heavy_fallback": ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.3,
        max_retries=2
    )
}

ROUTER_SYSTEM_PROMPT = """You are an ultra-fast prompt router. Classify the user's request into one category:
- simple: greetings, definitions, translations, quick factual questions, short summaries
- coding: writing code, debugging, SQL queries, regex, code refactoring
- reasoning: math problems, logic puzzles, multi-step deduction, data analysis
- system_design: software architecture, scalability, microservices, database schemas, caching
- creative: stories, marketing copy, brainstorming, poems, open-ended writing

Also provide a confidence score from 0.0 to 1.0."""

# ---------------------------------------------------------
# 3. HYBRID ROUTING + STREAMING EXECUTION
# ---------------------------------------------------------
def decide_route(prompt: str) -> str:
    # Fast-Path: Skip classifier API call for very short messages (0ms overhead)
    if len(prompt.split()) <= 5 and "?" not in prompt:
        return "simple"

    try:
        decision: RouteDecision = classifier_llm.invoke([
            SystemMessage(content=ROUTER_SYSTEM_PROMPT),
            HumanMessage(content=prompt)
        ])
        # Safety upgrade: if unsure, send to the strongest reasoning model
        if decision.confidence < 0.75:
            return "reasoning"
        return decision.category
    except Exception:
        return "simple"

def stream_routed_response(prompt: str) -> Generator[str, None, None]:
    category = decide_route(prompt)
    worker = WORKERS[category]
    print(f"[Router -> {category.upper()} | Model: {worker.model_name}]\n")

    try:
        for chunk in worker.stream([HumanMessage(content=prompt)]):
            if chunk.content:
                yield chunk.content
    except Exception as e:
        print(f"\n[Fallback triggered due to: {e}]\n")
        for chunk in WORKERS["groq_heavy_fallback"].stream([HumanMessage(content=prompt)]):
            if chunk.content:
                yield chunk.content

# ---------------------------------------------------------
# 4. RUN TEST
# ---------------------------------------------------------
if __name__ == "__main__":
    queries = [
        "Hello there",
        "Design a rate limiter using Redis for 100k requests per second.",
        "Write an async Python function using httpx to fetch multiple URLs concurrently."
    ]

    for q in queries:
        print("=" * 60)
        print(f"USER: {q}")
        for token in stream_routed_response(q):
            print(token, end="", flush=True)
        print("\n")