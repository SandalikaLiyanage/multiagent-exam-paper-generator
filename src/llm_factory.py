"""
LLM factory: creates LangChain LLM instances for OpenAI (GPT-4o) and
Ollama (Llama 3 70B).
"""
from langchain_openai import ChatOpenAI
from langchain_community.llms import Ollama
from langchain_community.chat_models import ChatOllama

from src.config import OPENAI_API_KEY, OLLAMA_BASE_URL, OLLAMA_MODEL


def get_openai_llm(temperature: float = 0.7, model: str = "gpt-4o") -> ChatOpenAI:
    """Create a direct OpenAI LLM instance."""
    return ChatOpenAI(
        model=model,
        temperature=temperature,
        api_key=OPENAI_API_KEY,
        max_tokens=8192,
        max_retries=3,
        request_timeout=180,
    )


def get_ollama_llm(temperature: float = 0.7) -> ChatOllama:
    """Create an Ollama Llama 3 70B instance."""
    return ChatOllama(
        model=OLLAMA_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=temperature,
    )


def get_llm(provider: str = "openai", temperature: float = 0.7):
    """
    Factory function to create an LLM based on provider string.

    Args:
        provider: "openai" for GPT-4o, "ollama" for Llama 3 70B
        temperature: Sampling temperature
    """
    if provider == "openai":
        return get_openai_llm(temperature=temperature)
    elif provider == "ollama":
        return get_ollama_llm(temperature=temperature)
    else:
        raise ValueError(f"Unknown LLM provider: {provider}. Use 'openai' or 'ollama'.")
