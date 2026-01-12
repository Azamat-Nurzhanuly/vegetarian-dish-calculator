import httpx


class BaseClient:
  def __init__(self, base_url: str, timeout: float = 5.0):
    self.client = httpx.AsyncClient(
      base_url=base_url,
      timeout=timeout
    )

  async def close(self):
    await self.client.aclose()
