from api.base_client import BaseAPIClient
from playwright.sync_api import APIResponse


class PostsAPI(BaseAPIClient):
    ENDPOINT = "/posts"

    def get_all_posts(self) -> APIResponse:
        return self.get(self.ENDPOINT)

    def get_post_by_id(self, post_id: int | str) -> APIResponse:
        return self.get(f"{self.ENDPOINT}/{post_id}")

    def get_post_by_id_safe(self, post_id: int | str) -> APIResponse:
        return self.get_safe_json(f"{self.ENDPOINT}/{post_id}")

    def create_post(self, payload: dict) -> APIResponse:
        return self.post(self.ENDPOINT, data=payload)

    def update_post(self, post_id: int, payload: dict) -> APIResponse:
        return self.put(f"{self.ENDPOINT}/{post_id}", data=payload)

    def partial_update_post(self, post_id: int, payload: dict) -> APIResponse:
        return self.patch(f"{self.ENDPOINT}/{post_id}", data=payload)

    def delete_post(self, post_id: int) -> APIResponse:
        return self.delete(f"{self.ENDPOINT}/{post_id}")

    def head_posts(self) -> APIResponse:
        return self.head(self.ENDPOINT)
