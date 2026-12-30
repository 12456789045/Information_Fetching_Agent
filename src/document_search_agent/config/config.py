# import os
# from dotenv import load_dotenv
# from langchain.chat_models import init_chat_model
# from langchain_groq import ChatGroq

# load_dotenv()


# class Config:
#     GROQ_API_KEY = os.getenv("GROQ_API_KEY")
#     GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

#     G_LLM_MODEL = "qwen/qwen3.8-27b"
#     G_MODEL_PROVIDER = "groq"
#     GO_LLM_MODEL = "gemini-3.1-flash-lite"

#     CHUNK_SIZE = 500
#     CHUNK_OVERLAP = 90

#     DEFAULT_URLS = [
#         "https://lilianweng.github.io/posts/2023-06-23-agent/",
#         "https://lilianweng.github.io/posts/2024-04-12-diffusion-video/",
#     ]

#     @classmethod
#     def get_llm(cls):
#         os.environ["GROQ_API_KEY"] = cls.GROQ_API_KEY
#         return init_chat_model(
#             model=cls.G_LLM_MODEL,
#             model_provider=cls.G_MODEL_PROVIDER,
#             api_key=cls.GROQ_API_KEY,
#             temperature=0.1,
#         )

import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

# Load environment variables
load_dotenv()


class Config:

    # API Keys
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

    # Groq Configuration
    G_LLM_MODEL = "qwen/qwen3.8-27b"
    G_MODEL_PROVIDER = "groq"

    # Google Gemini Configuration
    GO_LLM_MODEL = "gemini-3.1-flash-lite"
    GO_MODEL_PROVIDER = "google_genai"

    # Document Chunking
    CHUNK_SIZE = 500
    CHUNK_OVERLAP = 90

    # Default URLs
    DEFAULT_URLS = [
        "https://lilianweng.github.io/posts/2023-06-23-agent/",
        "https://lilianweng.github.io/posts/2024-04-12-diffusion-video/",
    ]

    @classmethod
    def get_llm(cls, provider="groq"):

        if provider == "groq":

            if not cls.GROQ_API_KEY:
                raise ValueError("GROQ_API_KEY is missing from .env file")

            return init_chat_model(
                model=cls.G_LLM_MODEL,
                model_provider=cls.G_MODEL_PROVIDER,
                api_key=cls.GROQ_API_KEY,
                temperature=0.1,
            )

        elif provider == "google":

            if not cls.GOOGLE_API_KEY:
                raise ValueError("GOOGLE_API_KEY is missing from .env file")

            return init_chat_model(
                model=cls.GO_LLM_MODEL,
                model_provider=cls.GO_MODEL_PROVIDER,
                api_key=cls.GOOGLE_API_KEY,
                temperature=0.1,
            )

        else:
            raise ValueError(f"Unsupported model provider: {provider}")
