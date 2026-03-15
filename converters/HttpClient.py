import requests
import time
from typing import Optional

from .LoggerManager import LoggerManager

class HttpClient:
    def __init__(self, max_retries=3, retry_delay=2, timeout=10):
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.timeout = timeout
        self.logger = LoggerManager.get_logger("CurrencyApiClient")

    def fetch_rates(self, url: str) -> Optional[dict]:
        for attempt in range(self.max_retries):
            try:
                response = requests.get(url, timeout=self.timeout)
                response.raise_for_status()
                data = response.json()
                return data.get('rates')
            except requests.RequestException as e:
                self.logger.error(f"Attempt {attempt + 1} failed: {e}")
                time.sleep(self.retry_delay)
        self.logger.error("Max retries reached. Failed to fetch rates.")
        return None