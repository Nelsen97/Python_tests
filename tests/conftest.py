import pytest
from api.auth_api import AuthApi

@pytest.fixture(scope="session")
def admin_token():
    auth = AuthApi()
    token = auth.login()
    assert token is not None, "Не удалось получить токен!"
    return token
