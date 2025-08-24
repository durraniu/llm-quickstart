import requests
from chatlas import ChatGoogle
from dotenv import load_dotenv

load_dotenv()  # Loads GOOGLE_API_KEY from the .env file

# Define a simple tool for getting the current weather
def get_weather(latitude: float, longitude: float):
    """
    Get the current weather for a location using latitude and longitude.
    """
    base_url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m,relative_humidity_2m",
    }

    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.text
    except requests.RequestException as e:
        return f"Error fetching weather data: {str(e)}"


chat = ChatGoogle(
    system_prompt=(
        "You are a helpful assistant that can check the weather. "
        "Use your best guess for the latitude and longitude of the provided area name. "
        "Report results in metric units."
    ),
)

chat.register_tool(get_weather)
chat.chat("What is the weather in Windsor, ON?")
