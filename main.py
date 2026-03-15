from converters import *

def main():

    amount = float(input("Введите значение в USD:\n"))

    http_client = HttpClient()
    cache_manager = CacheManager()

    exchange_service = ExchangeRateService(http_client, cache_manager, 'USD')

    currencies = ["RUB", "EUR", "GBP", "CNY"]

    for currency in currencies:
        try:
            result = exchange_service.convert(amount, currency)
            print(f"{amount} USD to {currency}: {result}")
        except ValueError as e:
            print(f"Ошибка конвертации {currency}: {e}")


if __name__ == "__main__":
    main()