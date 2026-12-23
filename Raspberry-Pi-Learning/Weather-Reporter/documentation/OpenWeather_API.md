# OpenWeather API

The project uses the OpenWeather current-weather endpoint:

`https://api.openweathermap.org/data/2.5/weather`

The city and API key are sent as query parameters. The response contains weather information in JSON format.

## Fields used
- `main.temp`: Temperature in Kelvin by default.
- `main.pressure`: Atmospheric pressure in hPa.
- `main.humidity`: Relative humidity in percent.
- `weather[0].description`: Text description of the weather.
- `name`: Returned location name.

## Temperature conversion
`Temperature (°C) = Temperature (K) − 273.15`

## Error handling
The program handles common cases such as an unknown city (HTTP 404), an invalid API key (HTTP 401), connection failures, and unexpected response data.

Keep API keys outside source code. Never commit credentials to a public repository.
