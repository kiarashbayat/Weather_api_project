import requests

try:
  city = input('enter a city: ').capitalize()

  api_1 = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

  response = requests.get(api_1)



  data = response.json()


  latitude = data["results"][0]["latitude"]
  longitude = data["results"][0]["longitude"]


  weather_code = {
      0: "Clear sky",

      1: "Mainly clear",
      2: "Partly cloudy",
      3: "Overcast",

      45: "Fog",
      48: "Depositing rime fog",

      51: "Light drizzle",
      53: "Moderate drizzle",
      55: "Dense drizzle",

      56: "Light freezing drizzle",
      57: "Dense freezing drizzle",

      61: "Slight rain",
      63: "Moderate rain",
      65: "Heavy rain",

      66: "Light freezing rain",
      67: "Heavy freezing rain",

      71: "Slight snow",
      73: "Moderate snow",
      75: "Heavy snow",
      77: "Snow grains",

      80: "Slight rain showers",
      81: "Moderate rain showers",
      82: "Violent rain showers",

      85: "Slight snow showers",
      86: "Heavy snow showers",

      95: "Thunderstorm",

      96: "Thunderstorm with slight hail",
      99: "Thunderstorm with heavy hail"
  }

  api_2 = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,weather_code"


  response2 = requests.get(api_2)

  data = response2.json()

  print(f"""
        
        City:{city},
        
        Temperature: {data["current"]["temperature_2m"]} Celsius
        
        Temperature(F): {data["current"]["temperature_2m"]*1.8 + 32 :.1f} Fahrenheit
        
        
        Weather: {weather_code[data["current"]["weather_code"]]}
        
        """)
  
except (KeyError , IndexError):
  print(" enter a valid city name")
  
except Exception:
  print(" you have an error")