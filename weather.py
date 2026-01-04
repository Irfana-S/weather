import requests
from datetime import datetime

API_KEY = "b5f61dfe6"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

city = input("Enter city name: ")

params = {
    "q": city,
    "appid": API_KEY,
    "units": "metric"
}

response = requests.get(BASE_URL, params=params)
data = response.json()

if response.status_code == 200:
    main = data["main"]
    weather = data["weather"][0]
    wind = data["wind"]

    # Time handling
    timestamp = data["dt"]
    timezone = data["timezone"]
    local_time = datetime.utcfromtimestamp(timestamp + timezone)

    print("\nWeather Report")
    print("---------------------------")
    print("City:", city)
    print("Date:", local_time.strftime("%d-%m-%Y"))
    print("Time:", local_time.strftime("%I:%M %p"))
    print("----------------------------")
    print("Temperature:", main["temp"], "°C")
    print("Feels Like:", main["feels_like"], "°C")
    print("Humidity:", main["humidity"], "%")
    print("Condition:", weather["description"].title())
    print("Wind Speed:", wind["speed"], "m/s")

else:
    print("\nError!")
    print("Reason:", data.get("message", "Unknown error"))
