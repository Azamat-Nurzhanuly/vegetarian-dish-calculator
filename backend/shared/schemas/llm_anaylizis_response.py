import re

from pydantic import BaseModel, Field, field_validator


class VegetarianDish(BaseModel):
  name: str = Field(description="Name of the dish")
  description: str = Field(description="Description of the dish")
  score: float = Field(description="Similarity score to the vegetarian database")
  price: float = Field(description="Price of the dish")


class FilteredMenu(BaseModel):
  vegetarian_dishes: list[VegetarianDish]


class AnalyzedDishes(VegetarianDish):
  is_vegetarian: bool = Field(description="Is dish vegetarian or not", default=False)

  @field_validator('price', mode='before')
  @classmethod
  def parse_price(cls, v):
    if isinstance(v, str):
      cleaned = re.sub(r'[^\d.]', '', v.replace(',', '.'))
      if not cleaned:
        return 0.0
      return float(cleaned)
    return v


class LLMVegiDishAnalysisResult(BaseModel):
  dishes: list[AnalyzedDishes]
