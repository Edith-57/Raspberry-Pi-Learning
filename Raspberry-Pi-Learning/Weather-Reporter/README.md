# Weather Reporter System

A Python weather-reporting application based on the Pantech Raspberry Pi Master Class Day 11 lesson. It retrieves current weather information from OpenWeather, displays selected measurements, and can announce the report using eSpeak.

## Features
- Accepts a city name.
- Requests current weather data from OpenWeather.
- Extracts weather description, temperature, pressure, and humidity.
- Converts temperature from Kelvin to Celsius.
- Optionally announces the report using eSpeak.

## Requirements
- Python 3
- `requests` package
- OpenWeather API key
- eSpeak for speech output (Linux/Raspberry Pi OS)

Install dependencies:

```bash
python3 -m pip install requests
sudo apt-get update
sudo apt-get install espeak
```

## API key setup

Set the API key as an environment variable instead of hard-coding it.

Linux / Raspberry Pi OS:
```bash
export OPENWEATHER_API_KEY="your_api_key_here"
```

Windows PowerShell:
```powershell
$env:OPENWEATHER_API_KEY="your_api_key_here"
```

Run:
```bash
python3 source_code/WeatherReporter.py
```

## Workflow
1. User enters a city.
2. Python sends an HTTP GET request to OpenWeather.
3. The API returns JSON data.
4. Python extracts the weather information.
5. Temperature is converted to Celsius and the report is displayed.
6. eSpeak announces the report when available.

## Testing status
Prepared from the Day 11 course example with improved API-key handling and error handling. Physical Raspberry Pi and speaker testing has not been performed.

## Security
Do not commit API keys or other credentials. Revoke or regenerate any key that has already been exposed.
