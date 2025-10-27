from dataclasses import dataclass, field, asdict
from typing import Dict


@dataclass
class PricePlan:
    name: str
    megabytes: int
    seconds: int
    sms: int
    price: float
    validityDate: int
    id: int = field(default=None, repr=False)
    createdAt: str = field(default=None, repr=False)
    updatedAt: str = field(default=None, repr=False)

    def to_dict(self) -> Dict:
        return {k: v for k, v in asdict(self).items() if v is not None}