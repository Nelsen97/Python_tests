import requests
from typing import Optional
from config.settings import BASE_URL, ADMIN_USERNAME, ADMIN_PASSWORD

class AuthApi:
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url.rstrip('/')

    def login(self, username: Optional[str] = None, password: Optional[str] = None) -> str:
        payload = {
            "username": username or ADMIN_USERNAME,
            "password": password or ADMIN_PASSWORD
        }
        response = requests.post(f"{self.base_url}/auth/sign_in", json=payload)
        response.raise_for_status()
        data = response.json()
        token = data.get("content", {}).get("token")

        if not token:
            raise ValueError(f"Token not found in response: {data}")
        print(f"\nToken: \n{token}\n")
        return token
