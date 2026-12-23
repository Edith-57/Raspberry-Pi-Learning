import os
import requests
import subprocess

API_KEY = os.getenv("OPENWEATHER_API_KEY")  # Read the API key from the environment.
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    if not API_KEY:
        raise RuntimeError("OPENWEATHER_API_KEY environment variable is not set.")

    response = requests.get(
        BASE_URL,
        params={"appid": API_KEY, "q": city},
        timeout=10
    )  # Send the weather request to OpenWeather.

    response.raise_for_status()  # Detect unsuccessful HTTP responses.
    return response.json()  # Convert the JSON response into Python data.


def main():
    city = input("Enter city name: ").strip()

    if not city:
        print("Please enter a city name.")
        return

    try:
        weather = get_weather(city)
        details = weather["main"]
        description = weather["weather"][0]["description"]

        temperature_c = details["temp"] - 273.15
        pressure = details["pressure"]
        humidity = details["humidity"]

        report = (
            f"Weather in {weather.get('name', city)}: {description}. "
            f"Temperature: {temperature_c:.1f} degrees Celsius. "
            f"Pressure: {pressure} hectopascals. "
            f"Humidity: {humidity} percent."
        )

        print(report)

        try:
            subprocess.run(["espeak", report], check=False)  # Convert the report into speech.
        except FileNotFoundError:
            print("eSpeak is not installed; displaying the report only.")

    except requests.exceptions.HTTPError as error:
        status = error.response.status_code if error.response is not None else None
        if status == 404:
            print("City not found. Check the city name.")
        elif status == 401:
            print("API key is invalid or not yet active.")
        else:
            print(f"Weather API error: {error}")
    except requests.exceptions.RequestException as error:
        print(f"Could not connect to the weather service: {error}")
    except (KeyError, IndexError, ValueError) as error:
        print(f"Unexpected weather data received: {error}")
    except RuntimeError as error:
        print(error)


if __name__ == "__main__":
    main()
