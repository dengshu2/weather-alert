
from dataclasses import dataclass
import os
from typing import Optional

# try to load dotenv if available, otherwise just use os.environ
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

@dataclass
class QWeatherConfig:
    kid: str
    sub: str
    host: str
    location_id: str
    private_key_path: str

    @classmethod
    def from_env(cls) -> "QWeatherConfig":
        # Get defaults, all sensitive or user-specific values should be loaded from env
        return cls(
            kid=os.getenv("QWEATHER_KID", ""),
            sub=os.getenv("QWEATHER_SUB", ""),
            host=os.getenv("QWEATHER_HOST", ""), # Removed user specific host
            location_id=os.getenv("QWEATHER_LOCATION_ID", ""), # Removed user specific location
            private_key_path=os.getenv("QWEATHER_PRIVATE_KEY_PATH", ""), # Removed local path
        )

    def validate(self):
        """Simple validation to ensure required fields are present."""
        missing = []
        if not self.kid: missing.append("QWEATHER_KID")
        if not self.sub: missing.append("QWEATHER_SUB")
        if not self.host: missing.append("QWEATHER_HOST")
        if not self.location_id: missing.append("QWEATHER_LOCATION_ID")
        if not self.private_key_path: missing.append("QWEATHER_PRIVATE_KEY_PATH")

        if missing:
            raise ValueError(f"Missing required configuration: {', '.join(missing)}. Please check your .env file.")

config = QWeatherConfig.from_env()
# Optional: Validate immediately or let client fail later.
# config.validate()
