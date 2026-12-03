import pytest
from data.test_data import API_BASE_URL


@pytest.fixture
def api_base_url():
    return API_BASE_URL
