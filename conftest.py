import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver_path = ChromeDriverManager().install()

    if driver_path.endswith("THIRD_PARTY_NOTICES.chromedriver"):
        driver_path = os.path.join(os.path.dirname(driver_path), "chromedriver")

    service = Service(driver_path)

    driver = webdriver.Chrome(service=service, options=options)
    driver.get("https://beta-ask.u.ae/en/uask")

    yield driver
    driver.quit()
