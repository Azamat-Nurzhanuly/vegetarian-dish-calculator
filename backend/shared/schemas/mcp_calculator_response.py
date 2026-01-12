from pydantic import BaseModel


class MCPCalculatorResponse(BaseModel):
  total_price: float
