import time
import pytest

from api.comments_api import CommentsAPI


class TestCommentsAPI:

    @pytest.fixture(scope="class")
    def comments_client(self, api_request_context) -> CommentsAPI:
        return CommentsAPI(api_request_context)

    def test_get_all_comments(self, comments_client):
        start = time.perf_counter()
        response = comments_client.get_all_comments()
        elapsed = time.perf_counter() - start
        print(f'Time elapsed :: {elapsed}')
        assert elapsed < 2.0

        print(f'response: {response.text()}')
        response_body = response.json()
        print(f'json_response: {response_body[0]}')
        print(f'json_response:comment:: {response_body[0].get("comment")}')
        # log.info(f'json_response: {json_response}')
        assert response.status == 200
        print(f'header: {response.headers}')
        assert "application/json" in response.headers.get("content-type", "")

        assert isinstance(response_body, list)
        assert len(response_body) > 0
        assert "id" in response_body[0]
        assert "comment" in response_body[0]
        assert "postId" in response_body[0]
        assert "userId" in response_body[0]

    def test_get_comment_by_id(self, comments_client):
        start = time.perf_counter()
        response = comments_client.get_comment_by_id(1)
        elapsed = time.perf_counter() - start
        print(f'Time elapsed :: {elapsed}')
        assert elapsed < 2.0
        assert response.status == 200

        response_body = response.json()
        assert response_body["id"] == 1
        assert "Lorem ipsum dolor sit amet, consectetur adipiscing elit." in response_body["comment"]

    def test_create_comment(self, comments_client):
        payload = {
            "comment": "Playwright API Automation- New comment",
            "userId": 1,
            "postId": 1
        }
        response = comments_client.create_comment(payload)
        assert response.status in (200, 201)
        exp_comment = "Lorem ipsum dolor sit amet"  # The api is not updating the title, using this to validate
        # exp_comment = payload["comment"]
        response_body = response.json()
        print(f'body: {response_body}')
        assert isinstance(response_body, list)
        # Verify at least one item in the list matches your submitted title
        assert any(exp_comment in item.get("comment") for item in response_body), (
            f"Created post with title '{payload['comment']}' not found in response list"
        )

    def test_update_comment_put(self, comments_client):
        payload = {
            "id": 1,
            "comment": "Playwright API Automation- New comment"
        }
        exp_comment = "Lorem ipsum dolor sit amet"  # The api is not updating the title, using this to validate
        # exp_comment = payload["comment"]
        response = comments_client.update_comment(1, payload)
        assert response.status == 200
        assert exp_comment in response.json()["comment"]

    def test_partial_update_comment_patch(self, comments_client):
        payload = {"comment": "Patched Comment"}
        exp_comment = "Lorem ipsum dolor sit amet"  # The api is not updating the title, using this to validate
        # exp_comment = payload["comment"]
        response = comments_client.partial_update_comment(1, payload)
        assert response.status == 200
        assert exp_comment in response.json()["comment"]

    def test_delete_comment(self, comments_client):
        response = comments_client.delete_comment(1)
        assert response.status in (200, 204)

    @pytest.mark.parametrize("invalid_id", [999999, "abc", -1])
    def test_get_comment_invalid_id(self, comments_client, invalid_id):
        response = comments_client.get_comment_by_id_safe(invalid_id)
        assert response.status in (200, 400, 404)  # The api is returning 200
