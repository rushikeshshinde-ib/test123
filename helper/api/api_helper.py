import allure

from pages.api.api_basic import ApiBasic


class ApiHelper:
    def __init__(self, api, logger):
        self._basic = ApiBasic(api, logger)

    @allure.step("POST and check the status")
    def post_expecting_status(self, endpoint, payload, status, auth="none"):
        response = self._basic.post(endpoint, payload, auth=auth)
        self._basic.assert_status(response, status)
        return self._basic.json_body(response)

    @allure.step("GET and check the status")
    def get_expecting_status(self, endpoint, status, auth="none"):
        response = self._basic.get(endpoint, auth=auth)
        self._basic.assert_status(response, status)
        return self._basic.json_body(response)

    @allure.step("Check the API rejects an invalid token")
    def assert_rejected(self, endpoint, status=401, method="get", payload=None):
        return self._basic.assert_rejected(endpoint, status, method=method, payload=payload)

    @allure.step("Log in and check the status")
    def login_expecting_status(self, status):
        response = self._basic.login_response()
        self._basic.assert_status(response, status)
        return self._basic.json_body(response)