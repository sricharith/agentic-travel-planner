import requests

def get_weather(city, dates):
    # Mocked response for now
    return [{"date": d, "weather": "Sunny", "temp": "30°C"} for d in dates]