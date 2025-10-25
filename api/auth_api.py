import requests
from config.settings import BASE_URL, ADMIN_USERNAME, ADMIN_PASSWORD

class AuthApi:
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url

    def login(self):
        payload = {
            "username": ADMIN_USERNAME,
            "password": ADMIN_PASSWORD
        }
        response = requests.post(f"{self.base_url}/auth/sign_in", json=payload)
        response.raise_for_status()
        data = response.json()
        return data.get("content").get("token")
