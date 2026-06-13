from api_utils.weather_api import WeatherAPI

api = WeatherAPI("67b3ea881080acfcd82a86c743311be4")

weather = api.get_weather("Hyderabad")

print("\nWeather Report")
print("-" * 30)

print(
    f"City: {weather['name']}"
)

print(
    f"Temperature: {weather['main']['temp']}°C"
)

print(
    f"Feels Like: {weather['main']['feels_like']}°C"
)

print(
    f"Humidity: {weather['main']['humidity']}%"
)

print(
    f"Condition: {weather['weather'][0]['description']}"
)