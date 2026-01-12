from fastapi import FastAPI, Depends
from langchain.agents import AgentExecutor
from langchain_core.vectorstores import InMemoryVectorStore

from backend.llm_service import lifespan
from backend.llm_service.dependencies import get_vector_store, get_agent_executor
from backend.llm_service.llm import analyze_menu
from backend.shared.schemas.ocr_response import OCRExtractTextResponse

app = FastAPI(lifespan=lifespan)


@app.post("/analyze-menu")
async def start_analysis(
  texts: OCRExtractTextResponse,
  vector_store: InMemoryVectorStore = Depends(get_vector_store),
  agent_executor: AgentExecutor = Depends(get_agent_executor)
):
  res = []
  for text in texts.texts:
    veg_dishes = await analyze_menu(text.text, vector_store, agent_executor)
    if veg_dishes:
      res.append(veg_dishes)
  return res


if __name__ == "__main__":
  import uvicorn

  uvicorn.run(app, host="localhost", port=8002)
