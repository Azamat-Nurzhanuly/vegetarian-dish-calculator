from backend.shared import AppSettings


class Settings(AppSettings):
  APP_NAME: str = "gateway-service"
  OCR_SERVICE_URL: str = "http://localhost:8001"
  LLM_SERVICE_URL: str = "http://localhost:8002"
  HTTP_TIMEOUT: float = 3000

  class Config:
    env_file = ".env"
    case_sensitive = True


settings = Settings()
