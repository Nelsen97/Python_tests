from api.priceplan_api import PricePlanApi
from models.priceplan_dto import PricePlan
from tests.conftest import admin_token


def test_create_priceplan(admin_token):
    api = PricePlanApi(token=admin_token)
    plan = PricePlan(
        name="Test Plan xvxcvcx333333",
        megabytes=1000,
        seconds=500,
        sms=100,
        price=199.99,
        validityDate=30
    )
    response = api.create_priceplan(plan.__dict__)
    print(response.content.decode("utf-8"))

    assert response.status_code == 201, f"Unexpected status: {response.status_code}"
    data = response.json()
    assert data['content']['name'] == plan.name

