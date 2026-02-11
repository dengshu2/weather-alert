
import csv
from pathlib import Path
from typing import List, Dict, Optional

class LocationManager:
    def __init__(self, csv_path: str = None):
        if csv_path is None:
             # Default to data/China-City-List-latest.csv in the project root
             # Assuming location_manager.py is in the root
             base_dir = Path(__file__).parent
             self.csv_path = base_dir / "data" / "China-City-List-latest.csv"
        else:
            self.csv_path = Path(csv_path)

        self.locations = []
        self._load_data()

    def _load_data(self):
        """Load CSV data into memory."""
        if not self.csv_path.exists():
            print(f"⚠️ Warning: Location data file not found at {self.csv_path}")
            return

        try:
            with open(self.csv_path, mode="r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                self.locations = list(reader)
        except Exception as e:
            print(f"❌ Error loading location data: {e}")

    def search_city(self, name: str) -> List[Dict]:
        """
        Search for a city by name (Chinese or English).
        Returns a list of matching location dictionaries.
        """
        if not name:
            return []

        name_lower = name.lower()
        results = []
        for loc in self.locations:
            # Check Chinese Name (exact or partial match)
            if name in loc.get("Location_Name_ZH", "") or name in loc.get("Adm2_Name_ZH", ""):
                 results.append(loc)
                 continue

            # Check English Name (case-insensitive)
            if name_lower in loc.get("Location_Name_EN", "").lower():
                results.append(loc)

        return results

    def get_location_id(self, name: str) -> Optional[str]:
        """
        Get the Location ID for a specific city name.
        Returns the ID of the first match, or None if not found.
        """
        results = self.search_city(name)
        if results:
            return results[0].get("Location_ID")
        return None

    def get_location_by_id(self, location_id: str) -> Optional[Dict]:
        """
        Get location details by Location ID.
        """
        for loc in self.locations:
            if loc.get("Location_ID") == location_id:
                return loc
        return None

if __name__ == "__main__":
    # Test the manager
    manager = LocationManager()
    city_name = "Guangzhou"
    print(f"Searching for {city_name}...")
    results = manager.search_city(city_name)
    for loc in results:
        print(f"Found: {loc['Location_Name_ZH']} ({loc['Location_Name_EN']}) - ID: {loc['Location_ID']}")

    city_name_zh = "北京"
    print(f"\nSearching for {city_name_zh}...")
    results = manager.search_city(city_name_zh)
    for loc in results:
        print(f"Found: {loc['Location_Name_ZH']} ({loc['Location_Name_EN']}) - ID: {loc['Location_ID']}")
