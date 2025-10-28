import configparser
import pytest
from playwright.sync_api import sync_playwright
import os
import allure

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "properties.conf")

@pytest.fixture(scope="session")
def config():
    config = configparser.ConfigParser()
    config.read(CONFIG_PATH)
    return config

@pytest.fixture(scope="function", autouse=True)
def page(config):
    with allure.step("Запуск браузера и открытие страницы"):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                device_scale_factor=1,
            )
            page = context.new_page()
            page.goto(config["app"]["base_url"])
            page.evaluate("window.moveTo(0, 0); window.resizeTo(screen.width, screen.height);")
            yield page
            browser.close()
