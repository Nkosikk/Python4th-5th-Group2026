import pytest
from selenium import webdriver

@pytest.fixture
def setup(browser):
    if browser.lower() == "Chrome":
        driver = webdriver.Chrome()

    elif browser.lower() == "edge":
        driver = webdriver.Edge()

    else:
        driver = webdriver.Firefox()

    return driver


def pytest_addoption(parser):
    parser.addoption("--browser")


@pytest.fixture
def browser(request):
    return request.config.getoption("browser")
