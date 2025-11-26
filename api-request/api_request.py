import requests
import os
from dotenv import load_dotenv
from loguru import logger


def fetch_date(api_url, querystring, headers):
    try:
        response = requests.get(api_url, headers=headers, params=querystring)
        response.raise_for_status()  # Raise an error for bad responses
        logger.info("API request successful.")
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.info(f"An error occurred: {e}")
        raise
    

def mock_fetch_date():
    return {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2025-11-25 21:20', 'localtime_epoch': 1764105600, 'utc_offset': '-5.0'}, 'current': {'observation_time': '02:20 AM', 'temperature': 12, 'weather_code': 296, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0033_cloudy_with_light_rain_night.png'], 'weather_descriptions': ['Light Rain, Mist'], 'astro': {'sunrise': '06:55 AM', 'sunset': '04:31 PM', 'moonrise': '11:27 AM', 'moonset': '09:02 PM', 'moon_phase': 'Waxing Crescent', 'moon_illumination': 19}, 'air_quality': {'co': '153.85', 'no2': '12.85', 'o3': '78', 'so2': '4.35', 'pm2_5': '6.15', 'pm10': '6.65', 'us-epa-index': '1', 'gb-defra-index': '1'}, 'wind_speed': 18, 'wind_degree': 173, 'wind_dir': 'S', 'pressure': 1017, 'precip': 1.3, 'humidity': 90, 'cloudcover': 100, 'feelslike': 10, 'uv_index': 0, 'visibility': 8, 'is_day': 'no'}}


# response = mock_fetch_date()
# logger.info(response)
