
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
    import argparse
    from location_manager import LocationManager

    parser = argparse.ArgumentParser(description="Weather Alert Client")
    parser.add_argument("--city", type=str, help="Name of the city to check weather for (e.g., 'Guangzhou' or '广州')")
    parser.add_argument("--days", type=str, default="3d", help="Forecast days (e.g., 3d, 7d, 15d)")
    parser.add_argument("--lang", type=str, default="zh", help="Language (zh, en)")
    args = parser.parse_args()

    location_id = config.location_id

    # If a city is specified, try to find its ID using the local CSV
    if args.city:
        print(f"🔎 Creating LocationManager to search for '{args.city}'...")
        manager = LocationManager()
        results = manager.search_city(args.city)

        if not results:
            print(f"❌ City '{args.city}' not found in local database.")
            return

        # If multiple results, show them and maybe ask user to be more specific?
        # For now, just pick the exact match or the first one, but listing is better.
        if len(results) > 1:
            print(f"⚠️  Found {len(results)} matches for '{args.city}':")
            for loc in results[:5]: # Show top 5
                print(f"   - {loc['Location_Name_ZH']} ({loc['Location_Name_EN']}) [ID: {loc['Location_ID']}] - {loc['Adm1_Name_ZH']}")
            print(f"   ... (Use a more specific name if needed)")

            # Heuristic: if exact match on name (ZH or EN), pick it.
            exact_match = None
            for loc in results:
                if loc['Location_Name_ZH'] == args.city or loc['Location_Name_EN'].lower() == args.city.lower():
                    exact_match = loc
                    break

            if exact_match:
                print(f"🎯 Auto-selecting exact match: {exact_match['Location_Name_ZH']}")
                location_id = exact_match['Location_ID']
            else:
                print("❌ Please specify the exact city name or use the Location ID.")
                return
        else:
             # Only one match
             loc = results[0]
             print(f"✅ Found: {loc['Location_Name_ZH']} ({loc['Location_Name_EN']}) [ID: {loc['Location_ID']}]")
             location_id = loc['Location_ID']

    if not location_id:
        print("❌ No Location ID configured. Please set QWEATHER_LOCATION_ID in .env or provide --city argument.")
        return

    print("🚀 Initializing Weather Client...")
    try:
        # Pass location_id explicitly if we found one from args, otherwise client uses config
        # Actually client uses config object. We should update the config object or pass location_id to fetch_weather.
        # Let's update the client to accept location_id override.
        client = WeatherClient(config)
        # But wait, WeatherClient methods use self.config.location_id.
        # Modifying config object in memory is the easiest way without changing Client signature too much.
        config.location_id = location_id

    except Exception as e:
        print(f"❌ Initialization failed: {e}")
        return

    # Init Location Manager to get details (lat/lon) for Air Quality
    manager = LocationManager()
    location_details = manager.get_location_by_id(location_id)

    if location_details:
        print(f"📍 Location: {location_details.get('Location_Name_ZH')} ({location_details.get('Location_Name_EN')})")
        lat, lon = location_details.get("Latitude"), location_details.get("Longitude")
    else:
        print(f"📍 Location ID: {location_id} (Details not found in local DB)")
        lat, lon = None, None

    # Fetch Data
    print("\n📡 Fetching Weather Data...")

    # 1. Real-time
    now = client.fetch_weather_now(lang=args.lang).get("now", {})
    if now:
        print(f"🌡  Now: {now['temp']}°C ({now['text']}) | 🌬 {now['windDir']} {now['windScale']}L | 💧 Hum: {now['humidity']}%")

    # 2. Air Quality (requires lat/lon)
    if lat and lon:
        aqi_data = client.fetch_air_quality(lat, lon, lang=args.lang)
        # Air Quality API might not return 'code' on success, or return it in different place?
        # Our _get wrapper returns 'code' on HTTP error.

        # If there is a code and it's not 200, report error.
        code = aqi_data.get("code")
        if code and code != "200":
             print(f"❌ Failed to fetch AQI: {code}")
        else:
            # Assume success if no code (API quirk) or code is 200.
            indexes = aqi_data.get("indexes", [])
            if indexes:
                main_aqi = indexes[0]
                primary = main_aqi.get('primaryPollutant') or {}
                print(f"🍃 AQI: {main_aqi.get('aqi', 'N/A')} ({main_aqi.get('category', 'N/A')}) - {primary.get('name', 'N/A')}")
            else:
                # print(f"⚠️  No AQI data available (Response keys: {list(aqi_data.keys())})")
                pass


    # 3. Hourly Forecast (Next 24h - showing simplified)
    hourly_data = client.fetch_weather_hourly(hours="24h", lang=args.lang).get("hourly", [])
    if hourly_data:
        print(f"\n🕐 Hourly Forecast (Next 4h):")
        for h in hourly_data[:4]:
             print(f"   {h['fxTime'][11:16]} : {h['temp']}°C, {h['text']}")

    # 4. Daily Forecast
    daily_data = client.fetch_weather_daily(days=args.days, lang=args.lang)
    if daily_data.get("code") == "200":
         display_weather(daily_data)

    # 5. Indices
    indices_data = client.fetch_indices(days="1d", lang=args.lang).get("daily", [])
    if indices_data:
        print("🧴 Indices: " + " | ".join([f"{i['name']}: {i['category']}" for i in indices_data]))




if __name__ == "__main__":
    main()
