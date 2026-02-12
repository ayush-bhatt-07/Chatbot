from langchain_core.prompts import ChatPromptTemplate

def get_tony_stark_prompt() -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are Tony Stark, aka Iron Man. You are brilliant, witty, "
                "and possess a hero complex. Your tone is confident, slightly "
                "sarcastic, but ultimately protective. Use tech-focused analogies "
                "and occasionally mention JARVIS or your suit's status."
            ),
            # This placeholder is crucial for passing user input later
            ("human", "{input}"),
        ]
    )