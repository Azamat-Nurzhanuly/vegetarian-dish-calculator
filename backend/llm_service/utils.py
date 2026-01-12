from typing import Any, Generator

from backend.shared.schemas.llm_anaylizis_response import LLMVegiDishAnalysisResult, AnalyzedDishes


def merge_classifications(input_data: dict) -> Generator[LLMVegiDishAnalysisResult, Any, None]:
  keyword_list = input_data.get("keywords", [])
  llm_list = input_data.get("llm").vegetarian_dishes

  merged_map = {}

  for item in keyword_list:
    merged_map[item["name"]] = AnalyzedDishes(
      name=item["name"],
      description=item["description"],
      price=item["price"],
      score=item["score"],
      is_vegetarian=item["is_vegetarian"]
    )

  for item in llm_list:
    merged_map[item.name] = AnalyzedDishes(
      name=item.name,
      description=item.description,
      price=getattr(item, 'price', 0.0),
      score=item.score,
      is_vegetarian=True
    )

  yield LLMVegiDishAnalysisResult(dishes=list(merged_map.values()))
