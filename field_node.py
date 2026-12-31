import sys

import requests


def main():

    if len(sys.argv) != 3:
        sys.exit("Too few arguments")

    parameters = {
        "latitude": float(sys.argv[1]),
        "longitude": float(sys.argv[2]),
        "timezone": "auto",
        "hourly": [
            "relative_humidity_2m",
            "soil_moisture_9_to_27cm",
            "temperature_2m",
            "precipitation",
        ],
        "forecast_hours": 24,
    }
    requests_weather(parameters)


def requests_weather(parameters):
    try:
        response = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params=parameters,
            timeout=(3.0, 10.0),
        )
        response.raise_for_status()
        data = response.json()
        temperature_2m = data["hourly"]["temperature_2m"]
        relative_humidity_2m = data["hourly"]["relative_humidity_2m"]
        soil_moisture_9_to_27cm = data["hourly"]["soil_moisture_9_to_27cm"]
        precipitation = data["hourly"]["precipitation"]
        print(f"""Temp: min {min(temperature_2m)} °C, max {max(temperature_2m)} °C, avg {round(sum(temperature_2m) / len(temperature_2m))} °C
        Humidity: min {min(relative_humidity_2m)} %, max {max(relative_humidity_2m)} %, avg {round(sum(relative_humidity_2m) / len(relative_humidity_2m))} %
        Soil Moisture: min {min(soil_moisture_9_to_27cm)} m³/m³, max {max(soil_moisture_9_to_27cm)} m³/m³, avg {(sum(soil_moisture_9_to_27cm) / len(soil_moisture_9_to_27cm)):.2f} m³/m³
        Rain (next 24h): {sum(precipitation)} mm
        """)

    except requests.exceptions.Timeout as e:
        print(f"The request timed out: {e}")
    except requests.exceptions.JSONDecodeError:
        print("Failed to parse response payload as JSON. It might be empty or HTML.")
    except requests.exceptions.RequestException:
        sys.exit("An unexpected error occurred")


if __name__ == "__main__":
    main()
