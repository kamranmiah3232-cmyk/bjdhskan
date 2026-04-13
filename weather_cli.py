import requests
import sys

API_KEY = 'your_api_key_here'
BASE_URL = 'http://api.openweathermap.org/data/2.5/weather'


def get_weather(city):
    try:
        response = requests.get(f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric")
        data = response.json()

        if data['cod'] != 200:
            print(f"City {city} not found!")
            return

        weather = data['main']
        temperature = weather['temp']
        pressure = weather['pressure']
        humidity = weather['humidity']
        weather_description = data['weather'][0]['description']

        print(f"Temperature: {temperature}°C")
        print(f"Pressure: {pressure} hPa")
        print(f"Humidity: {humidity}%")
        print(f"Description: {weather_description.capitalize()}")
    except Exception as e:
        print(f"Error getting weather data: {str(e)}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python weather_cli.py <city>")
        sys.exit(1)
    city = sys.argv[1]
    get_weather(city)