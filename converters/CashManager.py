import json, os, time
from .LoggerManager import LoggerManager

class CacheManager:
    def __init__(self, expiry=3600):
        self.expiry = expiry
        self.logger = LoggerManager.get_logger("CacheManager")

    def load(self, cache_file: str):
        if os.path.exists(cache_file):
            try:
                with open(cache_file, 'r') as f:
                    data = json.load(f)
                    if time.time() - data.get('timestamp', 0) < self.expiry:
                        return data.get('rates')
            except (json.JSONDecodeError, KeyError) as e:
                self.logger.warning(f"Invalid cache file: {e}")
        return None

    def save(self, cache_file: str, rates: dict):
        try:
            with open(cache_file, 'w') as f:
                json.dump({'timestamp': time.time(), 'rates': rates}, f)
        except IOError as e:
            self.logger.error(f"Error saving cache: {e}")