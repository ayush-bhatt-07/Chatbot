import os
from llm import get_llm
from prompts import get_tony_stark_prompt

def start_stark_terminal():
    # Initialize the systems
    llm = get_llm()
    prompt_template = get_tony_stark_prompt()
    chain = prompt_template | llm

    print("\n--- STARK INDUSTRIES TERMINAL: ONLINE ---")
    print("Type 'exit' or 'quit' to power down the suit.\n")

    while True:
        user_input = input("YOU: ")

        if user_input.lower() in ["exit", "quit"]:
            print("TONY STARK: Copy that. Powering down. JARVIS, take over.")
            break

        if not user_input.strip():
            continue

        try:
            # Generate the Stark response
            response = chain.invoke({"input": user_input})
            print(f"\nTONY STARK: {response.content}\n")
        except Exception as e:
            print(f"SYSTEM ERROR: Suit integrity compromised. {e}")

if __name__ == "__main__":
    start_stark_terminal()