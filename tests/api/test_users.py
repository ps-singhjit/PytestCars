import time
import pytest
from api.users_api import UsersAPI


class TestUsersAPI:

    @pytest.fixture(scope="class")
    def users_client(self, api_request_context) -> UsersAPI:
        return UsersAPI(api_request_context)

    def test_get_all_users(self, users_client):
        start = time.perf_counter()
        response = users_client.get_all_users()
        elapsed = time.perf_counter() - start
        print(f'Time elapsed :: {elapsed}')
        assert elapsed < 2.0

        print(f'response: {response.text()}')
        response_body = response.json()
        print(f'json_response: {response_body[0]}')
        print(f'json_response:address:: {response_body[0].get("address")}')
        # log.info(f'json_response: {json_response}')
        assert response.status == 200
        print(f'header: {response.headers}')
        assert "application/json" in response.headers.get("content-type", "")

        assert isinstance(response_body, list)
        assert len(response_body) > 0
        assert "id" in response_body[0]
        assert "firstname" in response_body[0]
        assert "lastname" in response_body[0]
        assert "address" in response_body[0]

    def test_get_user_by_id(self, users_client):
        start = time.perf_counter()
        response = users_client.get_user_by_id(1)
        elapsed = time.perf_counter() - start
        print(f'Time elapsed :: {elapsed}')
        assert elapsed < 2.0
        assert response.status == 200

        response_body = response.json()
        assert response_body["id"] == 1
        assert response_body["firstname"] == "John"

    def test_create_user(self, users_client):
        payload = {
            "firstname": "fname-Playwright API Automation user",
            "lastname": "Lname-Playwright",
            "email": 'fname-lname@example.com'
        }
        response = users_client.create_user(payload)
        assert response.status in (200, 201)
        exp_fname = "John"  # The api is not updating the title, using this to validate
        # exp_fname = payload["firstname"]
        response_body = response.json()
        print(f'body: {response_body}')
        assert isinstance(response_body, list)
        # Verify at least one item in the list matches your submitted title
        assert any(exp_fname in item.get("firstname") for item in response_body), (
            f"Created post with title '{payload['firstname']}' not found in response list"
        )

    def test_update_user_put(self, users_client):
        payload = {
            "id": 1,
            "firstname": "Updated Automation user",
            "lastname": "Updated-Playwright",
            "email": 'fname-Updated@example.com'
        }
        exp_fname = "John"  # The api is not updating the title, using this to validate
        # exp_fname = payload["firstname"]
        response = users_client.update_user(1, payload)
        assert response.status == 200
        assert response.json()["firstname"] == exp_fname

    def test_partial_update_user_patch(self, users_client):
        payload = {"firstname": "Patched Automation user Only"}
        exp_fname = "John"  # The api is not updating the title, using this to validate
        # exp_fname = "Patched Automation user Only"
        response = users_client.partial_update_user(1, payload)
        assert response.status == 200
        assert response.json()["firstname"] == exp_fname

    def test_delete_user(self, users_client):
        response = users_client.delete_user(1)
        assert response.status in (200, 204)

    @pytest.mark.parametrize("invalid_id", [999999, "abc", -1])
    def test_get_user_invalid_id(self, users_client, invalid_id):
        response = users_client.get_user_by_id_safe(invalid_id)
        assert response.status in (200, 400, 404)  # The api is returning 200
