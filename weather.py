import requests

API_KEY = "89f4972f45c45622770fb167c679d6b3"
CITY = "Jalandhar"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

params = {
    "q": CITY,
    "appid": API_KEY,
    "units": "metric"  
}

response = requests.get(BASE_URL, params=params)

if response.status_code == 200:
    data = response.json()
    temperature = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    weather = data["weather"][0]["description"]

    print(f"Current temperature in {CITY}: {temperature}°C")
    print(f"Feels like: {feels_like}°C")
    print(f"Weather condition: {weather}")
else:
    print("Error fetching weather data")
