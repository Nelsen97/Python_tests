import uuid

import pytest

from models.priceplan_dto import PricePlan


def test_create_priceplan(priceplan_api, unique_name):
    plan = PricePlan(
        name=unique_name,
        megabytes=1000,
        seconds=500,
        sms=100,
        price=199.99,
        validityDate=30
    )
    response = priceplan_api.create_priceplan(plan.to_dict())
    print(response.content.decode("utf-8"))
    assert response.status_code == 201, f"Неожиданный статус: {response.status_code}"
    data = response.json()
    assert data['content']['name'] == plan.name


# Нельзя создать объект с отсутствующим полем
@pytest.mark.parametrize("missing_field",
                         ['name', 'megabytes', 'seconds', 'sms', 'price', 'validityDate']
                         )
def test_create_priceplan_with_missing_field(priceplan_api, base_plan_data, missing_field):
    del base_plan_data[missing_field]
    response = priceplan_api.create_priceplan(base_plan_data)
    print("\n", response.content.decode("utf-8"))
    assert response.status_code == 400, (
        f"API должно вернуть 400 при отсутствии поля '{missing_field}', "
        f"получено: {response.status_code}"
    )


@pytest.mark.xfail(reason="Bug: API принимает негативные значения для числовых полей. Ticket: ?")
@pytest.mark.parametrize("field_name, negative_value", [
    pytest.param('megabytes', -100, id="negative_megabytes"),
    pytest.param('seconds', -100, id="negative_seconds"),
    pytest.param('sms', -100, id="negative_sms"),
    pytest.param('price', -100, id="negative_price"),
    pytest.param('validityDate', -100, id="negative_validityDate")
])
def test_create_priceplan_with_negative_values(priceplan_api, base_plan_data, field_name, negative_value):
    base_plan_data[field_name] = negative_value
    response = priceplan_api.create_priceplan(base_plan_data)
    print("\n", response.content.decode("utf-8"))
    assert response.status_code == 400, (
        f"API должно отклонить негативное значение {negative_value} "
        f"для поля '{field_name}'"
    )


@pytest.mark.parametrize("field_name, zero_value", [
    pytest.param('megabytes', 0, id="zero_value"),
    pytest.param('seconds', 0, id="zero_value"),
    pytest.param('sms', 0, id="zero_value"),
    pytest.param('price', 0, id="zero_value"),
])
def test_create_priceplan_with_zero_values(priceplan_api, base_plan_data, field_name, zero_value):
    base_plan_data[field_name] = zero_value
    response = priceplan_api.create_priceplan(base_plan_data)
    print("\n", response.content.decode("utf-8"))
    assert response.status_code == 201, (
        f"API должно отклонить нулевое значение "
        f"для поля '{field_name}'")


def test_create_priceplan_for_1_day(priceplan_api, base_plan_data):
    base_plan_data['validityDate'] = 1
    response = priceplan_api.create_priceplan(base_plan_data)
    print("\n", response.content.decode("utf-8"))
    assert response.status_code == 201


def test_create_priceplan_with_max_value(priceplan_api, base_plan_data):
    base_plan_data['validityDate'] = 999999999
    response = priceplan_api.create_priceplan(base_plan_data)
    print("\n", response.content.decode("utf-8"))
    assert response.status_code == 201, (
        f"Допускаю, что нет лимита на валидность тарифа, получили статус: {response.status_code}"
    )

@pytest.mark.parametrize("invalid_name", [
    pytest.param("", marks=pytest.mark.xfail(reason="Bug: пустая строка принимается"), id="empty_string"),
    pytest.param(None, id="none_value"),
    pytest.param(" ", marks=pytest.mark.xfail(reason="Bug: пробелы принимаются"), id="whitespace")
])
def test_create_priceplan_with_invalid_name(priceplan_api, base_plan_data, invalid_name):
    base_plan_data['name'] = invalid_name
    response = priceplan_api.create_priceplan(base_plan_data)
    print("\n", response.content.decode("utf-8"))
    assert response.status_code == 400, (
        f"API должно отклонить пустые строки, а получено: {response.status_code}")
    assert "Укажите название тарифного плана." in response.text

def test_create_priceplan_with_existing_name(priceplan_api, base_plan_data):
    response = priceplan_api.create_priceplan(base_plan_data)
    name_from_initial_response = response.json().get("content").get("name")
    get_response_object = priceplan_api.get_priceplan_by_name(name_from_initial_response)
    name_of_existing_tariff = get_response_object.json().get("content", {}).get("name")

    base_plan_data['name'] = name_of_existing_tariff
    response = priceplan_api.create_priceplan(base_plan_data)
    print("\n", response.content.decode("utf-8"))
    assert response.status_code == 400, (f"Должен выдать ошибку о существовании плана с таким же названием, "
                                         f"а получено: {response.status_code}")

def test_create_priceplan_with_oversized_name(priceplan_api, base_plan_data):
    base_plan_data['name'] = 'A' * 81
    response = priceplan_api.create_priceplan(base_plan_data)
    print("\n", response.content.decode("utf-8"))
    assert response.status_code == 400, (
        f"API должно отклонить строку превышающую максимальную длину, получено: {response.status_code}"
    )

# Проверка на ограничение длины названия тарифа в 80 символов
def test_create_priceplan_with_max_name_length(priceplan_api, base_plan_data):
    base_plan_data['name'] = 'A' * 44 + uuid.uuid4().__str__()
    response = priceplan_api.create_priceplan(base_plan_data)
    print("\n", response.content.decode("utf-8"))
    assert response.status_code == 201, (
        f"API должно принимать максимальную длину (80), получено: {response.status_code}"
    )