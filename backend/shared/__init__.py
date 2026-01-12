from pydantic_settings import BaseSettings


class AppSettings(BaseSettings):
  LANGCHAIN_TRACING_V2: bool = True
  LANGCHAIN_API_KEY: str = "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"
  LANGCHAIN_PROJECT: str = "VegetarianDishCalculator"
  LANGCHAIN_ENDPOINT: str = "https://api.smith.langchain.com"


shared_settings = AppSettings()
