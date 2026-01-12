from . import nlp
from backend.llm_service.config import settings


class KeywordClassifier:
  @staticmethod
  def is_vegi(dish: dict) -> bool:
    dish_description = f"{dish.get('name', '')} {dish.get('description', '')}".lower()
    doc = nlp(dish_description)

    found_veg_marker = any(token.lemma_ in settings.VEGETARIAN_KEYWORDS for token in doc)
    if found_veg_marker:
      return True

    for token in doc:
      if token.lemma_ in settings.NON_VEGETARIAN_KEYWORDS:
        if any(child.dep_ == "neg" for child in token.head.children):
          continue
        return False

    return True

