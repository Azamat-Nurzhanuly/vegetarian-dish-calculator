from backend.shared import AppSettings


class Settings(AppSettings):
  APP_NAME: str = "llm-service"
  OLLAMA_HOST: str = "http://ollama:11434"
  LLM_MODEL: str = "qwen3:4b"
  EMBEDDING_MODEL: str = "all-minilm:l6-v2"
  VEGETARIAN_DISHES_FILE_PATH: str = "/data/vegetarian_dishes.json"
  VEGETARIAN_KEYWORDS: list[str] = ["vegetarian", "no meat", "plant based", "meat free",
                                    "meatless"]
  NON_VEGETARIAN_KEYWORDS: list[str] = ["meat", "beef", "pork", "chicken", "lamb", "bacon",
                                        "sausage", "fish", "salmon", "tuna", "shrimp", "prawn",
                                        "crab", "lobster", "turkey", "duck", "steak", "ham",
                                        "pepperoni", "gelatin", "lard"]
  KEYWORD_SEARCH_SCORE: float = 1

  MCP_SERVER_URL: str = "http://localhost:8003/sse"

  class Config:
    env_file = ".env"
    case_sensitive = True


settings = Settings()
