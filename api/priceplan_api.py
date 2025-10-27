from typing import Dict

import requests

from api.base_api import BaseApi


class PricePlanApi(BaseApi):

    def init(self, token=None):
        super().__init__(token=token)

    def create_priceplan(self, data: Dict) -> requests.Response:
        return self.post("/admin/priceplan/create", data=data)

    def update_priceplan(self, plan_id: int, data: Dict) -> requests.Response:
        return self.put(f"/admin/priceplan/{plan_id}", data=data)

    def get_priceplan_by_id(self, plan_id: int) -> requests.Response:
        return self.get(f"/admin/priceplan/{plan_id}")

    def get_priceplan_by_name(self, name: str) -> requests.Response:
        return self.get(f"/admin/priceplan/getByName/{name}")

    def get_all_priceplans(self) -> requests.Response:
        return self.get("/admin/priceplan/all")

    def delete_priceplan(self, plan_id: int) -> requests.Response:
        return self.delete(f"/admin/priceplan/delete/{plan_id}")

    def get_all_removed_priceplans(self) -> requests.Response:
        return self.get("/admin/priceplan/all-removed")

    def delete_all_priceplans(self) -> requests.Response:
        return self.delete("/admin/priceplan/delete/all")
