import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options as FirefoxOptions

def pytest_addoption(parser):
    parser.addoption("--browser", choices=["chrome", "firefox"], default="chrome")
    parser.addoption("--headless", action="store_true")

@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    if browser == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        browser_driver = webdriver.Firefox(options=options)
    else:
        options = Options()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,900")
        browser_driver = webdriver.Chrome(options=options)
    try:
        browser_driver.get(os.getenv("BASE_URL", "https://www.saucedemo.com/"))
        yield browser_driver
    finally:
        browser_driver.quit()
