
"""
Simple client for QWeather API using JWT authentication.
"""
import time
import json
import jwt
import httpx
from typing import Dict, Optional
from config import QWeatherConfig

class WeatherClient:
    def __init__(self, config: QWeatherConfig):
        self.config = config
        self.private_key = self._load_private_key()
        self.token = None # Store token if we want to reuse it, though current logic generates a new one per main run.

    def _load_private_key(self) -> str:
        """Loads and returns the private key content."""
        if not self.config.private_key_path:
            raise ValueError("Private key path is not configured.")
        try:
            with open(self.config.private_key_path, "r") as f:
                return f.read()
        except FileNotFoundError:
            raise FileNotFoundError(f"Private key not found at: {self.config.private_key_path}")

    def generate_token(self) -> str:
        """Generates a strictly valid JWT token for QWeather API."""
        now = int(time.time())
        payload = {
            "sub": self.config.sub,
            "iat": now - 30,   # Issue time: 30s ago to prevent clock skew issues
            "exp": now + 900,   # Expiration: 15 minutes
        }
        headers = {
            "kid": self.config.kid,
        }

        token = jwt.encode(
            payload,
            self.private_key,
            algorithm="EdDSA",
            headers=headers,
        )
        return token

    def _get(self, endpoint: str, params: Dict) -> Dict:
        """Generic GET request with JWT auth."""
        token = self.generate_token()
        url = f"https://{self.config.host}{endpoint}"
        headers = {"Authorization": f"Bearer {token}"}

        try:
            response = httpx.get(url, params=params, headers=headers)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            return {"code": str(e.response.status_code), "message": str(e)}
        except httpx.RequestError as e:
            return {"code": "network_error", "message": str(e)}

    def fetch_weather_daily(self, days: str = "3d", lang: str = "zh") -> Dict:
        """Fetches daily weather forecast (3d, 7d, 15d)."""
        return self._get(f"/v7/weather/{days}", {"location": self.config.location_id, "lang": lang})

    def fetch_weather_now(self, lang: str = "zh") -> Dict:
        """Fetches real-time weather."""
        return self._get("/v7/weather/now", {"location": self.config.location_id, "lang": lang})

    def fetch_indices(self, days: str = "1d", lang: str = "zh") -> Dict:
        """Fetches weather indices (1d, 3d)."""
        return self._get(f"/v7/indices/{days}", {"location": self.config.location_id, "lang": lang, "type": "1,3,2"}) # 1:Sport, 3:Dressing, 2:CarWash

    def fetch_weather_hourly(self, hours: str = "24h", lang: str = "zh") -> Dict:
        """Fetches hourly weather forecast (24h, 72h, 168h)."""
        return self._get(f"/v7/weather/{hours}", {"location": self.config.location_id, "lang": lang})

    def fetch_air_quality(self, lat: str, lon: str, lang: str = "zh") -> Dict:
        """Fetches real-time air quality using lat/lon."""
        # Note: Air quality uses a different path structure
        return self._get(f"/airquality/v1/current/{lat}/{lon}", {"lang": lang})

