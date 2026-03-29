import os
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
class LLMFactory:
    @staticmethod
    def get_model(provider="openai"):
        if provider == "openai":
            return ChatOpenAI(model="gpt-4o", temperature=0,api_key=os.getenv("OPENAI_API_KEY"))
        elif provider == "gemini":
            return ChatGoogleGenerativeAI(model="gemini-1.5-flash",api_key=os.getenv("GOOGLE_API_KEY"))
        return ChatOpenAI(model="gpt-4o-mini")