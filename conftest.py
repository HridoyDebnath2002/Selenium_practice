import json
import logging
from pathlib import Path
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
        logging.info('Opened demo application in %s', browser)
        yield browser_driver
    finally:
        logging.info('Closing %s browser', browser)
        browser_driver.quit()

@pytest.fixture
def demo_user():
    return json.loads((Path(__file__).parent / "test_data" / "users.json").read_text(encoding="utf-8"))

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed and report.when == "call":
        browser = item.funcargs.get("driver")
        if browser is not None:
            import re
            folder = Path("reports/screenshots")
            folder.mkdir(parents=True, exist_ok=True)
            name = re.sub(r"[^a-zA-Z0-9_.-]", "_", item.nodeid)
            try:
                browser.save_screenshot(str(folder / (name + ".png")))
            except Exception:
                logging.exception("Could not capture failure screenshot")
