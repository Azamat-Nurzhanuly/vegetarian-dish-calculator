from fastapi import Request
from langchain.agents import AgentExecutor
from langchain_core.tools import BaseTool
from langchain_core.vectorstores import InMemoryVectorStore


def get_vector_store(request: Request) -> InMemoryVectorStore:
  return request.app.state.vector_store


def get_mcp_context(request: Request) -> BaseTool:
  return request.app.state.mcp_context


def get_agent_executor(request: Request) -> AgentExecutor:
  return request.app.state.agent_executor
