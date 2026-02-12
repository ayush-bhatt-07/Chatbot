import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from prompts import get_tony_stark_prompt # Import your cool Stark prompt

load_dotenv()

def get_llm(
    model: str = "llama-3.1-8b-instant",
    temperature: float = 0.7,
    max_tokens: int = 1024,
    top_p: float = 1,
    stop: list[str] | None = None
) -> ChatGroq:
    # LangChain looks for GROQ_API_KEY automatically if load_dotenv() is called
    return ChatGroq(
        model=model,
        temperature=temperature,
        max_tokens=max_tokens,
        top_p=top_p,
        stop=stop
    )

if __name__ == "__main__":
    # Initialize the Suit and the AI
    llm = get_llm()
    prompt_template = get_tony_stark_prompt()

    # Link them together (Stark's specialized chain)
    chain = prompt_template | llm

    # Test the system
    print("--- SYSTEM INITIALIZED ---")
    response = chain.invoke({"input": "What's the plan for today, boss?"})
    print(f"TONY STARK: {response.content}")