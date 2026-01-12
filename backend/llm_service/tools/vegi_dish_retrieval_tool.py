from langchain_core.tools import tool
from langchain_core.vectorstores import InMemoryVectorStore


@tool(response_format="content_and_artifact")
def retrieve_vegi_dish_context(query: str,
                               vector_store: InMemoryVectorStore):
  """Retrieve information about vegetarian dish to help answer a query."""
  retrieved_with_scores = vector_store.similarity_search_with_score(query, k=1)
  serialized = ""
  artifact = []

  if retrieved_with_scores:
    serialized = "\n\n".join(
      f"Score: {score:.4f}\nContent: {doc.page_content}"
      for doc, score in retrieved_with_scores
    )

    artifact = [
      {"score": score, "content": doc.page_content}
      for doc, score in retrieved_with_scores
    ]

  return serialized, artifact
