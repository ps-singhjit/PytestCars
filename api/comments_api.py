from playwright.sync_api import APIResponse
from api.base_client import BaseAPIClient


class CommentsAPI(BaseAPIClient):
    ENDPOINT = "/comments"

    def get_all_comments(self) -> APIResponse:
        return self.get(self.ENDPOINT)

    def get_comment_by_id(self, comment_id: int | str) -> APIResponse:
        return self.get(f"{self.ENDPOINT}/{comment_id}")

    def get_comment_by_id_safe(self, comment_id: int | str) -> APIResponse:
        return self.get_safe_json(f"{self.ENDPOINT}/{comment_id}")

    def search_comment_by_id(self, comment_id: int) -> APIResponse:
        # Sends GET /comments?id=1 via APIRequestContext params
        return self.get(self.ENDPOINT, params={"id": comment_id})

    def create_comment(self, payload: dict) -> APIResponse:
        return self.post(self.ENDPOINT, data=payload)

    def update_comment(self, comment_id: int, payload: dict) -> APIResponse:
        return self.put(f"{self.ENDPOINT}/{comment_id}", data=payload)

    def partial_update_comment(self, comment_id: int, payload: dict) -> APIResponse:
        return self.patch(f"{self.ENDPOINT}/{comment_id}", data=payload)

    def delete_comment(self, comment_id: int) -> APIResponse:
        return self.delete(f"{self.ENDPOINT}/{comment_id}")
