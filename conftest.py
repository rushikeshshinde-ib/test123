import pytest
from playwright.sync_api import sync_playwright
from utils.logger import get_logger


@pytest.fixture
def logger(request):
    return get_logger(request.node.name)


@pytest.fixture
def api(request):
    if "page" in request.fixturenames:
        page = request.getfixturevalue("page")
        yield page.context.request
    else:
        with sync_playwright() as p:
            context = p.request.new_context()
            yield context
            context.dispose()