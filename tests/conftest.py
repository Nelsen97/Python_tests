import uuid
from typing import Dict

import pytest

from api.auth_api import AuthApi
from api.priceplan_api import PricePlanApi


@pytest.fixture(scope="session")
def admin_token():
    auth = AuthApi()
    token = auth.login()
    assert token is not None, "Не удалось получить токен!"
    return token


@pytest.fixture
def unique_name() -> str:
    return f"test_plan_{uuid.uuid4()}"


@pytest.fixture
def base_plan_data(unique_name: str) -> Dict:
    return {
        "name": unique_name,
        "megabytes": 1000,
        "seconds": 500,
        "sms": 100,
        "price": 9.99,
        "validityDate": 30
    }


@pytest.fixture
def priceplan_api(admin_token: str) -> PricePlanApi:
    return PricePlanApi(token=admin_token)
