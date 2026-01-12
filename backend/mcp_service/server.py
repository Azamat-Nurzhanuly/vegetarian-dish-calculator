from langsmith import traceable
from mcp.server.fastmcp import FastMCP

from backend.shared.schemas.llm_anaylizis_response import LLMVegiDishAnalysisResult
from backend.shared.schemas.mcp_calculator_response import MCPCalculatorResponse

mcp = FastMCP("DishCalculator", host="0.0.0.0", port=8000)


@traceable
@mcp.tool()
def calculate_total(llm_analysis_result: LLMVegiDishAnalysisResult) -> MCPCalculatorResponse:
  """ Calculates the total price """
  total_price = sum(
    dish.price for dish in llm_analysis_result.dishes if dish.is_vegetarian and dish.price)

  return MCPCalculatorResponse(total_price=total_price)


if __name__ == "__main__":
  mcp.run(transport="sse")
