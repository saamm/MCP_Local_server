import os
import requests
from dotenv import load_dotenv

from mcp.server.fastmcp import FastMCP

#load env variable
load_dotenv()

#initialize MCP server
mcp=FastMCP("weather")

#get env values for api
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
OPEN_WEATHER_URL = os.getenv("OPEN_WEATHER_URL")

@mcp.tool()
def get_weather(city: str) -> str:
  """
  Returns current weather forecast for a city using OpenWeatherMapAPI.
  """
  try:
    url = OPEN_WEATHER_URL
    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }
    response = requests.get(OPEN_WEATHER_URL,params=params)
    data = response.json()

    if response.status_code !=200 or "weather" not in data:
      return f"⚠️ Could not fetch weather for '{city}'"

    desc = data["weather"][0]["description"].capitalize()
    temp = data["main"]["temp"]
    location = data["name"]
    return f"{location}: {desc},{temp}°C"

  except Exception as e:
    return f"Error fetching weather: {str(e)}"

if __name__ =="__main__":
    # Initialize and run the server
    mcp.run(transport='stdio')

