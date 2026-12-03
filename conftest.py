import pytest
from utils.logger import get_logger


@pytest.fixture
def logger(request):
    return get_logger(request.node.name)
