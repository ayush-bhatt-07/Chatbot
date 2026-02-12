from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

load_dotenv()

def get_llm(
    model: str = "llama-3.1-8b-instant",
    temperature: float = 0.7, # Lowered slightly for more consistent "Stark" wit
    max_tokens: int = 1024,   # Changed from max_completion_tokens
    top_p: float = 1,
    stop: list[str] | None = None
) -> ChatGroq:
    return ChatGroq(
        model=model,
        temperature=temperature,
        max_tokens=max_tokens,
        top_p=top_p,
        stop=stop
        # 'stream' is usually handled in the .stream() method, not the constructor
    )

if __name__ == "__main__":
    llm = get_llm()
    
    # Modern LangChain uses .invoke() and Message objects
    prompt = "You are Tony Stark. Answer all the following questions behaving in a way like he behaves: confident, witty, cool, and a bit of a hero complex. Status report?"
    
    response = llm.invoke([HumanMessage(content=prompt)])
    
    print(response.content)

    from prompts import get_tony_stark_prompt
from llm import get_llm

llm = get_llm()
prompt_template = get_tony_stark_prompt()

# Create the chain
chain = prompt_template | llm

# Invoke with the input variable
response = chain.invoke({"input": "What's the plan for today, boss?"})
print(response.content)