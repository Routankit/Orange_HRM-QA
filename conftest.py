import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from playwright.sync_api import sync_playwright

BASE_URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

# Selenium Fixture

@pytest.fixture()
def selenium_driver():
    # ChromeDriverManager downloads the correct ChromeDriver automatically
    # Service wraps the driver executable path
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    driver.get(BASE_URL)
    yield driver          # test runs here
    driver.quit()         # runs after every test automatically

# Playwright fixture

@pytest.fixture()
def playwright_page():
    with sync_playwright() as p:
        # headless=False means you SEE the browser — good for learning
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(BASE_URL)
        yield page        # test runs here
        browser.close()   # runs after every test automatically
