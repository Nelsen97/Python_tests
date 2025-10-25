from api.base_api import BaseApi


class PricePlanApi(BaseApi):
    def create_priceplan(self, data: dict):
        return self.post("/admin/priceplan/create", data=data)

    def update_priceplan(self, plan_id: int, priceplan: dict):
        return self.put(f"/admin/priceplan/{plan_id}", json=priceplan)

    def get_priceplan(self, plan_id: int):
        return self.get(f"/admin/priceplan/{plan_id}")

    def get_all_priceplans(self):
        return self.get("/admin/priceplan/all")

    def delete_priceplan(self, plan_id: int):
        return self.delete(f"/admin/priceplan/{plan_id}")
