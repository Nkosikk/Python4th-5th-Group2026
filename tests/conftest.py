import pytest
from selenium import webdriver

@pytest.fixture
def setup(browser, request):
    headless = request.config.getoption("headless")
    if browser.lower() == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(options=options)

    elif browser.lower() == "edge":
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        driver = webdriver.Edge(options=options)

    else:
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
            options.add_argument("--width=1920")
            options.add_argument("--height=1080")
        driver = webdriver.Firefox(options=options)

    return driver


def pytest_addoption(parser):
    parser.addoption("--browser")
    parser.addoption("--headless", action="store_true", help="Run without a browser window")


@pytest.fixture
def browser(request):
    return request.config.getoption("browser")
