from playwright.sync_api import APIResponse
from api.base_client import BaseAPIClient


class UsersAPI(BaseAPIClient):
    ENDPOINT = "/users"

    def get_all_users(self) -> APIResponse:
        return self.get(self.ENDPOINT)

    def get_user_by_id(self, user_id: int | str) -> APIResponse:
        return self.get(f"{self.ENDPOINT}/{user_id}")

    def get_user_by_id_safe(self, user_id: int | str) -> APIResponse:
        return self.get_safe_json(f"{self.ENDPOINT}/{user_id}")

    def search_user_by_id(self, user_id: int) -> APIResponse:
        # Sends GET /users?id=1 via APIRequestContext params
        return self.get(self.ENDPOINT, params={"id": user_id})

    def create_user(self, payload: dict) -> APIResponse:
        return self.post(self.ENDPOINT, data=payload)

    def update_user(self, user_id: int, payload: dict) -> APIResponse:
        return self.put(f"{self.ENDPOINT}/{user_id}", data=payload)

    def partial_update_user(self, user_id: int, payload: dict) -> APIResponse:
        return self.patch(f"{self.ENDPOINT}/{user_id}", data=payload)

    def delete_user(self, user_id: int) -> APIResponse:
        return self.delete(f"{self.ENDPOINT}/{user_id}")
