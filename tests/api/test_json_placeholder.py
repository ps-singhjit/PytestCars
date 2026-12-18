from playwright.sync_api import Playwright

from utils.create_logs import logger

log = logger()


class TestJsonPlaceholder:
    def test_api_get_request(self, api_request_context) -> None:
        # base_url = "https://jsonplaceholder.org"
        # request_context = playwright.request.new_context(base_url=base_url)
        response = api_request_context.get("/users")
        print(f'response: {response.text()}')
        json_response = response.json()
        # print(f'json_response: {json_response}')
        # print(f'json_response: {json_response[0]}')
        print(f'json_response: {json_response[0].get("address")}')
        # log.info(f'json_response: {json_response}')
        assert response.status == 200
