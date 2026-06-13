import requests

class WeatherAPI:

    def __init__(self, api_key):
        self.api_key = api_key

    def get_weather(self, city):

        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}"
            f"&appid={self.api_key}"
            f"&units=metric"
        )

        response = requests.get(url)

        if response.status_code == 200:
            return response.json()

        return {
            "error": response.status_code
        }