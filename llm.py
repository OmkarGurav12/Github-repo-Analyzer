from langchain_openai import ChatOpenAI
import config

def create_openrouter_llm():
    return ChatOpenAI(
        model="openai/gpt-oss-120b",
        openai_api_base=config.API_BASE,
        openai_api_key=config.API_KEY,
        temperature=0.0,
    )
