import requests
import json
from datetime import datetime

class WeatherService:
    def __init__(self):
        # Using OpenWeatherMap API (free tier)
        self.api_key = "your_openweather_api_key"  # Replace with actual key
        self.base_url = "http://api.openweathermap.org/data/2.5"
    
    def get_current_weather(self, city):
        """Get current weather for a city"""
        try:
            url = f"{self.base_url}/weather"
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric'
            }
            response = requests.get(url, params=params, timeout=5)
            if response.status_code == 200:
                data = response.json()
                return {
                    'temperature': data['main']['temp'],
                    'description': data['weather'][0]['description'],
                    'humidity': data['main']['humidity'],
                    'wind_speed': data['wind']['speed'],
                    'icon': data['weather'][0]['icon']
                }
        except:
            pass
        return None
    
    def get_forecast(self, city, days=5):
        """Get weather forecast for a city"""
        try:
            url = f"{self.base_url}/forecast"
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric',
                'cnt': days * 8  # 8 forecasts per day (3-hour intervals)
            }
            response = requests.get(url, params=params, timeout=5)
            if response.status_code == 200:
                data = response.json()
                forecasts = []
                for item in data['list'][::8]:  # Take one per day
                    forecasts.append({
                        'date': datetime.fromtimestamp(item['dt']).strftime('%Y-%m-%d'),
                        'temperature': item['main']['temp'],
                        'description': item['weather'][0]['description'],
                        'icon': item['weather'][0]['icon']
                    })
                return forecasts
        except:
            pass
        return []

weather_service = WeatherService()