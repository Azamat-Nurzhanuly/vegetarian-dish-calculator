import json
from functools import partial
from typing import Any

from langchain.agents import AgentExecutor
from langchain_core.output_parsers import BaseOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnableParallel
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_ollama import ChatOllama

from backend.llm_service import settings
from backend.llm_service.dish_classifiers.keyword_classifier import KeywordClassifier
from backend.llm_service.tools.vegi_dish_retrieval_tool import retrieve_vegi_dish_context
from backend.llm_service.utils import merge_classifications
from backend.shared.schemas.llm_anaylizis_response import FilteredMenu, LLMVegiDishAnalysisResult
from backend.shared.schemas.mcp_calculator_response import MCPCalculatorResponse


class JSONListParser(BaseOutputParser):
  def parse(self, text: str):
    text = text.replace("```json", "").replace("```", "").strip()
    try:
      return json.loads(text)
    except Exception:
      return []


def validate_response(output):
  if not output:
    raise ValueError("Empty response from model.")
  return output


def empty_fallback(input_data):
  yield "No vegetarian dishes found."


def keyword_classification(dishes: list[dict]):
  yield [{**dish, "score": settings.KEYWORD_SEARCH_SCORE,
          "is_vegetarian": KeywordClassifier.is_vegi(dish)} for dish in dishes]


def filter_vegetarian_menu(menu_items: list, vector_store: InMemoryVectorStore):
  llm = ChatOllama(model=settings.LLM_MODEL, temperature=0)
  structured_llm = llm.with_structured_output(FilteredMenu)

  found_details = []
  for item in menu_items:
    query = f"Name: {item['name']}. Description: {item['description']}"
    res, artifact = retrieve_vegi_dish_context.func(query, vector_store)

    if artifact:
      best_match = artifact[0]
      found_details.append({
        "name": item['name'],
        "description": item['description'],
        "score": best_match['score']
      })
    else:
      found_details.append({
        "name": item['name'],
        "description": item['description'],
        "score": 0
      })

  prompt = f"""
    Analyze the following list of potentially vegetarian dishes: {found_details}.
    Return only those that are clearly vegetarian.
    """
  return structured_llm.invoke(prompt)


def llm_classification(dishes, vector_store: InMemoryVectorStore):
  yield filter_vegetarian_menu(dishes, vector_store)


async def classify_vegi_dishes(menu_text: str, vector_store: InMemoryVectorStore) -> Any:
  llm = ChatOllama(
    model=settings.LLM_MODEL,
    temperature=0
  )

  parser = JSONListParser()

  all_dish_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an assistant that extracts dishes from menus."),
    ("user", "Extract all dishes from the menu below. "
             "Return a JSON list of objects with keys: name, description, price.\n\nMenu:\n{menu_text}")
  ])

  llm_classification_vs = partial(llm_classification, vector_store=vector_store)

  parallel_classification = RunnableParallel(
    keywords=RunnableLambda(keyword_classification),
    llm=RunnableLambda(llm_classification_vs)
  )

  vegi_chain = (
    all_dish_prompt | llm | parser | RunnableLambda(validate_response)
    | parallel_classification | RunnableLambda(merge_classifications)
  ).with_fallbacks([RunnableLambda(empty_fallback)])

  return await vegi_chain.ainvoke(input={"menu_text": menu_text})


async def calculate_total_price(vegi_classification_result: LLMVegiDishAnalysisResult,
                                agent_executor: AgentExecutor) -> MCPCalculatorResponse:
  data_str = vegi_classification_result.model_dump_json()
  query = (
    f"Task: Get the total price for these dishes: {data_str}\n"
    "Step 1: Pass the data to known tool.\n"
    "Step 2: Use the tool result to provide the final answer in JSON format: total_price: <total price>.\n"
    "Constraint: Your own math is disabled. Use the tool."
  )

  result = await agent_executor.ainvoke({
    "input": query
  })
  return result["output"]


async def analyze_menu(menu_text: str, vector_store: InMemoryVectorStore,
                       agent_executor: AgentExecutor) -> MCPCalculatorResponse:
  vegi_classification_result: LLMVegiDishAnalysisResult = await classify_vegi_dishes(menu_text,
                                                                                     vector_store)

  total_price = await calculate_total_price(vegi_classification_result, agent_executor)
  return total_price
