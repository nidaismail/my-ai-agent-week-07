import httpx
from pydantic import BaseModel, Field

from agent.tools.tool import Tool


class WeatherArgs(BaseModel):
    city: str = Field(
        min_length=1,
        description="Name of the city to get current weather for (e.g. 'Karachi', 'London', 'Tokyo')",
    )

def get_weather(args: WeatherArgs) -> str:
    try:
        # 1. Turn the city name into latitude/longitude
        geo_response = httpx.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": args.city, "count": 1},
            timeout=10,
        )
        geo_response.raise_for_status()
        results = geo_response.json().get("results")
        if not results:
            return f"Could not find city: {args.city}"

        place = results[0]

        # 2. Fetch current weather for that location
        weather_response = httpx.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": place["latitude"],
                "longitude": place["longitude"],
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
            },
            timeout=10,
        )
        weather_response.raise_for_status()
        current = weather_response.json()["current"]

        return (
            f"{place['name']}, {place.get('country', '')}: "
            f"{current['temperature_2m']}°C, "
            f"humidity {current['relative_humidity_2m']}%, "
            f"wind {current['wind_speed_10m']} km/h"
        )
    except httpx.HTTPError as error:
        return f"Weather lookup failed: {error}"
        
weather_tool = Tool(
    name="get_weather",
    description="Get the current temperature, humidity, and wind speed for a given city",
    args=WeatherArgs,
    execute=get_weather,
)