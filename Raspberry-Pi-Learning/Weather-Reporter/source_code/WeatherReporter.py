import requests
import subprocess

api_key = "YOUR_API_KEY"
base_url = "https://api.openweathermap.org/data/2.5/weather?"

city_name = input("Enter city name: ")

# Construct the API request URL
complete_url = base_url + "appid=" + api_key + "&q=" + city_name

response = requests.get(complete_url)
x = response.json()

# Check whether the requested city exists
if response.status_code == 200:

    y = x["main"]

    Temp = y["temp"] - 273.15  # Convert Kelvin to Celsius
    Pressure = y["pressure"]
    Humid = y["humidity"]

    z = x["weather"]
    description = z[0]["description"]

    print("Weather:", description)
    print("Temperature (°C):", round(Temp, 2))
    print("Pressure (hPa):", Pressure)
    print("Humidity (%):", Humid)

    # Prepare the weather report for speech output
    data = f"Weather is {description}. Temperature is {round(Temp, 2)} degrees Celsius. Pressure is {Pressure}. Humidity is {Humid} percent."

    subprocess.call(["espeak", data])

else:
    print("City Not Found")
```