# pydantic is used for data validation and settings management using Python type annotations.
from pydantic import BaseModel
from typing import Dict

# This class represents the exchange rate data structure.
class ExchangeRate(BaseModel):
    result: str
    base_code: str
    conversion_rates: Dict[str, float]
    time_last_update_unix: int
    time_last_update_utc: str
    time_next_update_unix: int
    time_next_update_utc: str

    # This method retrieves the exchange rate for a given currency code.
    def get_rate(self, currency_code: str) -> float:
        try:
            return self.conversion_rates[currency_code]
        except KeyError:
            raise ValueError(f"Currency code '{currency_code}' not found in conversion rates.")
        
    # This method converts the amount from the base currency to the target currency using the exchange rate.
    def convert(self, amount: float, currency: str) -> float:
        return amount * self.get_rate(currency)