
#!/usr/bin/env python3
"""
Weather Alert Main Script
Fetches and displays weather information.
"""
import json
from config import config
from client import WeatherClient

def display_weather(data: dict) -> None:
    """Formats and prints weather data to stdout."""
    code = data.get("code")
    if code != "200":
        print(f"❌ API Error, Status Code: {code}")
        if "message" in data:
            print(f"   Message: {data['message']}")
        else:
            print(f"   Full Response: {json.dumps(data, ensure_ascii=False, indent=2)}")
        return

    print("=" * 60)
    print(f"🌤  Weather Forecast (Location: {config.location_id})")
    print(f"📅 Update Time: {data.get('updateTime', 'N/A')}")
    print("=" * 60)

    for day in data.get("daily", []):
        print(f"\n📆 {day['fxDate']}")
        print(f"   🌡  Temp: {day['tempMin']}°C ~ {day['tempMax']}°C")
        print(f"   ☀️  Day: {day['textDay']}   🌙 Night: {day['textNight']}")
        print(f"   💨 Wind: {day['windDirDay']} {day['windScaleDay']} level")
        print(f"   💧 Humidity: {day['humidity']}%  Precip: {day['precip']}mm")
        print(f"   👁  Vis: {day['vis']}km  Pressure: {day['pressure']}hPa")
        print(f"   🔆 UV Index: {day['uvIndex']}")
        print(f"   🌅 Sunrise: {day.get('sunrise', 'N/A')}  🌇 Sunset: {day.get('sunset', 'N/A')}")

    print("\n" + "=" * 60)
    sources = data.get("refer", {}).get("sources", [])
    if sources:
        print(f"📊 Sources: {', '.join(sources)}")
    print("=" * 60)

def main():
    print("🚀 Initializing Weather Client...")
    try:
        client = WeatherClient(config)
    except Exception as e:
        print(f"❌ Initialization failed: {e}")
        return

    print(f"📡 Fetching weather data for LocationID: {config.location_id}...")
    try:
        data = client.fetch_weather()
        print(f"📥 API Response Code: {data.get('code')}\n")
        display_weather(data)

        # Debug output if needed
        # print("\n📋 Raw JSON Response:")
        # print(json.dumps(data, ensure_ascii=False, indent=2))

    except Exception as e:
        print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    main()
