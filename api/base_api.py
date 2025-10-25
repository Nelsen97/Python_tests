import requests
from config.settings import BASE_URL


class BaseApi:
    def __init__(self, token=None, base_url=BASE_URL):
        self.base_url = base_url
        self.token = token

    def _get_headers(self):
        headers = {"Content-Type": "application/json"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers

    def get(self, endpoint, **kwargs):
        return requests.get(f"{self.base_url}{endpoint}", headers=self._get_headers(), **kwargs)

    def post(self, endpoint, data=None, **kwargs):
        return requests.post(f"{self.base_url}{endpoint}", json=data, headers=self._get_headers(), **kwargs)

    def put(self, endpoint, data=None, **kwargs):
        return requests.put(f"{self.base_url}{endpoint}", json=data, headers=self._get_headers(), **kwargs)

    def delete(self, endpoint, **kwargs):
        return requests.delete(f"{self.base_url}{endpoint}", headers=self._get_headers(), **kwargs)
