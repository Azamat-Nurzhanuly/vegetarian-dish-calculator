import time
from contextlib import asynccontextmanager
from pathlib import Path

import httpx
from fastapi import FastAPI
from langchain import hub
from langchain.agents import create_structured_chat_agent, AgentExecutor
from langchain_community.document_loaders import JSONLoader
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_ollama import OllamaEmbeddings, ChatOllama

from backend.llm_service.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
  print("Waiting for Ollama models to be ready...")
  max_retries = 1
  for i in range(max_retries):
    try:
      response = httpx.get(f"{settings.OLLAMA_HOST}/api/tags")
      models = [m['name'] for m in response.json().get('models', [])]
      print(models)
      if settings.EMBEDDING_MODEL in models and settings.LLM_MODEL in models:
        print("Models are ready!")
        break
    except Exception:
      pass
    print(f"Retrying... ({i}/{max_retries})")
    time.sleep(10)

  print("Init vectorstore")
  embeddings = OllamaEmbeddings(model=settings.EMBEDDING_MODEL)
  vector_store = InMemoryVectorStore(embeddings)

  base_dir = Path(__file__).resolve().parent
  clean_env_path = settings.VEGETARIAN_DISHES_FILE_PATH.lstrip("/")
  json_path = base_dir / clean_env_path

  loader = JSONLoader(
    file_path=json_path,
    jq_schema='.[ ] | "Name: " + .name + ". Description: " + .description',
    text_content=False,
  )

  docs = loader.load()
  vector_store.add_documents(documents=docs)

  app.state.vector_store = vector_store

  print("Vector Store Init successful")

  client = MultiServerMCPClient({
    "main_server": {
      "transport": "sse",
      "url": settings.MCP_SERVER_URL
    }
  })

  app.state.mcp_tools = await client.get_tools()
  app.state.mcp_client = client

  model = ChatOllama(
    model=settings.LLM_MODEL,
    temperature=0
  )

  prompt = hub.pull("hwchase17/structured-chat-agent")
  instruction_fix = (
    "\n\nCRITICAL RULE: DO NOT perform any math or price calculations yourself. "
    "You MUST use the known tool to get the sum. "
    "If you provide a 'Final Answer' without calling the tool first, it is a failure."
  )
  prompt.messages[0].prompt.template += instruction_fix
  agent = create_structured_chat_agent(model, app.state.mcp_tools, prompt)
  app.state.agent_executor = AgentExecutor(
    agent=agent,
    tools=app.state.mcp_tools,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=3,
    max_execution_time=300,
    early_stopping_method="generate"
  )

  print("Successfully connected to MCP Server and initialized Agent")

  yield
  await app.state.mcp_context.__aexit__(None, None, None)
