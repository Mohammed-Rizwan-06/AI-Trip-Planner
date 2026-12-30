import os
from dotenv import load_dotenv
from typing import Any, Literal, Optional
from pydantic import BaseModel, Field
from utils.config_loader import load_config
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI


class ConfigLoader:
    def __init__(self):
        print(f"Initializing ConfigLoader...")
        self.config = self.load_config()

    def getitem(self, key):
        return self.config.get(key)

class ModelLoader(BaseModelLoader):
    model_provider: Literal["grok", "openai"] = "grok"
    config_loader: optional[ConfigLoader] = Field(default=None, exclude=True)

    def model_post_init(self, __context: Any) -> None:
        self.config = config_Loader()

    class Config:
        arbitrary_types_allowed = True

    def load_llm(self):
        """
        Load and return the LLM model based on the specified provider.
        """

        print(f"LLM loading...")
        print(f"Loading model with provider: {self.model_provider}")
        if self.model_provider == "grok":
            # Load Grok model
            print(f"Loading Grok model...")
            grok_api_key = os.getenv("GROK_API_KEY")
            model_name = self.config.getitem["llm"]["grok"]["model_name"]
            llm=ChatGrok(model=model_name, api_key=grok_api_key)
        elif self.model_provider == "openai":
            print(f"Loading OpenAI model...")
            openai_api_key = os.getenv("OPENAI_API_KEY")
            model_name = self.config["llm"]["openai"]["model_name"]
            llm=ChatOpenAI(model_name="o4-mini",api_key=openai_api_key)

        return llm