import requests

def get_coordinates(city_name, owm_api_key):
    try:
        url = f"http://api.openweathermap.org/geo/1.0/direct?q={city_name},IN&limit=1&appid={owm_api_key}"
        response = requests.get(url).json()
        if response:
            return response[0]['lat'], response[0]['lon'], response[0]['name']
        return None, None, None
    except Exception as e:
        return None, None, None

def get_weather_data(lat, lon, owm_api_key):
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={owm_api_key}&units=metric"
        response = requests.get(url).json()
        return {
            "temp": response['main']['temp'],
            "humidity": response['main']['humidity'],
            "wind_speed": response['wind']['speed'],
            "pressure": response['main']['pressure']
        }
    except Exception as e:
        return None

def get_owm_pollution(lat, lon, owm_api_key):
    try:
        url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={owm_api_key}"
        response = requests.get(url).json()
        data = response['list'][0]
        
        # OpenWeather returns AQI on a 1-5 scale. We map it to the standard 0-500 scale for visual impact.
        aqi_scale = data['main']['aqi']
        aqi_mapping = {1: 45, 2: 95, 3: 155, 4: 215, 5: 340}
        
        comps = data['components']
        return {
            "aqi": aqi_mapping.get(aqi_scale, 100),
            "pm25": comps.get('pm2_5', 0),
            "pm10": comps.get('pm10', 0),
            "dominant": "PM2.5" if comps.get('pm2_5', 0) > 30 else ("PM10" if comps.get('pm10', 0) > 50 else "Mixed")
        }
    except Exception as e:
        return None

def fetch_all_live_data(query, owm_key):
    lat, lon, standard_name = get_coordinates(query, owm_key)
    if not lat or not lon:
        return {"error": "Location not found. Try a different city."}
        
    weather = get_weather_data(lat, lon, owm_key)
    pollution = get_owm_pollution(lat, lon, owm_key)
    
    if not weather or not pollution:
        return {"error": "Failed to retrieve atmospheric data."}
        
    return {
        "location": standard_name,
        "lat": lat,
        "lon": lon,
        "weather": weather,
        "pollution": pollution
    }