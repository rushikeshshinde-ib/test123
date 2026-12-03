import pytest

from helper.api.api_helper import ApiHelper


class BaseApiTest:
    @pytest.fixture(autouse=True)
    def setup(self, api, logger):
        self.logger = logger
        self.apihelper = ApiHelper(api, logger)
        logger.info("API Test Started")
        yield
        logger.info("API Test Completed")