from abc import ABC, abstractmethod
from .LoggerManager import LoggerManager

class BaseExchangeService(ABC):
    BASE_URL = "https://api.exchangerate-api.com/v4/latest"
    BASE_CACHE_FILE = "exchange_rates.json"

    def __init__(self, http_client, cache_manager):
        self.http_client = http_client
        self.cache_manager = cache_manager

    @abstractmethod
    def get_rates(self):
        pass

    @abstractmethod
    def convert(self, amount, currency):
        pass

class ExchangeRateService(BaseExchangeService):
    CURRENCY = "USD"

    def __init__(self, http_client, cache_manager, currency):
        super().__init__(http_client, cache_manager)
        self.currency = currency
        self.logger = LoggerManager.get_logger("ExchangeRateService")

    def get_rates(self):
        cache_file = f"{self.currency}_{self.BASE_CACHE_FILE}"
        rates = self.cache_manager.load(cache_file)
        if rates:
            return rates

        url = f"{self.BASE_URL}/{self.currency}"
        rates = self.http_client.fetch_rates(url)
        if not rates:
            self.logger.error("Invalid response from exchange rate API")
            return None
        else:
            self.cache_manager.save(cache_file, rates)
            return rates

    def convert(self, amount, currency):
        rates = self.get_rates()
        if not rates or currency not in rates:
            raise ValueError("Currency not available")

        return amount * rates[currency]