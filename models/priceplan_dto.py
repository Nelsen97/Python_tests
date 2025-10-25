from dataclasses import dataclass

@dataclass
class PricePlan:
    name: str
    megabytes: int
    seconds: int
    sms: int
    price: float
    validityDate: int
