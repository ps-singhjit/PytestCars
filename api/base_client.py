import json
import allure
from playwright.sync_api import APIRequestContext, APIResponse
from utils.create_logs import logger

log = logger()


class BaseAPIClient:
    def __init__(self, request_context: APIRequestContext):
        self.request = request_context

    # def _log_to_allure(self, method: str, endpoint: str, response: APIResponse, payload=None):
    #     with allure.step(f"{method} {endpoint} -> {response.status}"):
    #         if payload is not None:
    #             allure.attach(
    #                 json.dumps(payload, indent=2),
    #                 name="Request Payload",
    #                 attachment_type=allure.attachment_type.JSON,
    #             )
    #         allure.attach(
    #             response.text() or "<Empty Body>",
    #             name=f"Response ({response.status})",
    #             attachment_type=allure.attachment_type.TEXT,
    #         )

    def get(self, endpoint: str, params: dict = None) -> APIResponse:
        response = self.request.get(endpoint, params=params)
        log.info(f"GET - Endpoint :: {endpoint} -> Status :: {response.status}")
        log.info(f"GET - Response :: {response.json()}")
        log.info(f"GET - Response-Header :: {response.headers}")
        return response

    def get_safe_json(self, endpoint: str, params: dict = None) -> APIResponse:
        response = self.request.get(endpoint, params=params)
        log.info(f"GET - Endpoint :: {endpoint} -> Status :: {response.status}")
        raw_body = response.text().strip()
        try:
            log.info(f"GET - Response :: {response.json()}")
            log.info(f"GET - Response-Header :: {response.headers}")
        except json.JSONDecodeError:
            log.info(f"GET - Response :: {raw_body}")
        return response

    def post(self, endpoint: str, data: dict) -> APIResponse:
        response = self.request.post(endpoint, data=data)
        log.info(f"POST - Endpoint :: {endpoint} -> Status :: {response.status}")
        log.info(f"POST - Response :: {response.json()}")
        log.info(f"POST - Response-Header :: {response.headers}")
        return response

    def put(self, endpoint: str, data: dict) -> APIResponse:
        response = self.request.put(endpoint, data=data)
        log.info(f"PUT - Endpoint :: {endpoint} -> Status :: {response.status}")
        log.info(f"PUT - Response :: {response.json()}")
        log.info(f"PUT - Response-Header :: {response.headers}")
        return response

    def patch(self, endpoint: str, data: dict) -> APIResponse:
        response = self.request.patch(endpoint, data=data)
        log.info(f"PATCH - Endpoint :: {endpoint} -> Status :: {response.status}")
        log.info(f"PATCH - Response :: {response.json()}")
        log.info(f"PATCH - Response-Header :: {response.headers}")
        return response

    def delete(self, endpoint: str) -> APIResponse:
        response = self.request.delete(endpoint)
        log.info(f"DELETE - Endpoint :: {endpoint} -> Status :: {response.status}")
        log.info(f"DELETE - Response :: {response.json()}")
        log.info(f"DELETE - Response-Header :: {response.headers}")
        return response

    def head(self, endpoint: str) -> APIResponse:
        response = self.request.head(endpoint)
        log.info(f"HEAD - Endpoint :: {endpoint} -> Status :: {response.status}")
        # log.info(f"HEAD - Response :: {response.json()}")
        # log.info(f"HEAD - Response-Header :: {response.headers}")
        return response
