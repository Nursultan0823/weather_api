import httpx

class Export:
    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    def __init__(self, api_key: str):
        self.api_key = api_key

    async def fetch_data(self, city_name: str) -> dict:
        params = {
            "q": city_name,
            "appid": self.api_key,
            "units": "metric",
        }

        async with httpx.AsyncClient(timeout=5) as client:
            response = await client.get(self.BASE_URL, params=params)
            response.raise_for_status()
            return response.json()
