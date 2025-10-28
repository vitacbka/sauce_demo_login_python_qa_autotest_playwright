from locators import (
    USERNAME_INPUT_LOCATOR,
    PASSWORD_INPUT_LOCATOR,
    LOGIN_BUTTON_LOCATOR,
    ERROR_MESSAGE_LOCATOR
)
import allure

from page.inventory_page import InventoryPage

from locators import (
    USERNAME_INPUT_LOCATOR,
    PASSWORD_INPUT_LOCATOR,
    LOGIN_BUTTON_LOCATOR,
    ERROR_MESSAGE_LOCATOR
)
import allure

from pages.inventory_page import InventoryPage


@allure.title("Login test")
@allure.description("Login test with valid credentials")
def test_login_positive(page, config):
    inventory_page = InventoryPage(page)

    username = config["credentials"]["valid_username"]
    password = config["credentials"]["valid_password"]
    with allure.step("Fill username input field with valid username"):
        page.fill(USERNAME_INPUT_LOCATOR, username)
    with allure.step("Fill password input field with valid password"):
        page.fill(PASSWORD_INPUT_LOCATOR, password)
    with allure.step("Click login button"):
        page.click(LOGIN_BUTTON_LOCATOR)
    with allure.step("Check if product list is visible"):
        assert inventory_page.is_loaded(), 'Product list should be visible after login'

@allure_title("Error message should be displayed when login with empty username and valid password")
@allure_description("Login test with empty username and valid password")
def test_login_with_empty_username_and_valid_password_negative(page, config):
    password = config["credentials"]["valid_password"]

    with allure.step("Do not fill username input field"):
        page.fill(USERNAME_INPUT_LOCATOR,"")

    with allure.step("Fill password input field with valid password"):
        page.fill(PASSWORD_INPUT_LOCATOR, password)

    with allure.step("Click login button"):
        page.click(LOGIN_BUTTON_LOCATOR)

    with allure.step("Check if error message is displayed"):
        assert page.is_visible(ERROR_MESSAGE_LOCATOR), "Error message is not displayed"

    with allure.step("Check if error message is correct"):
        expected_error_text_message = "Epic sadface: Username is required"
        actual_error_message = page.text_content(ERROR_MESSAGE_LOCATOR)
        assert expected_error_text_message in actual_error_message, \
            f"Expected ''{expected_error_text_message}', but got '{actual_error_message}"


def test_login_with_empty_password_and_valid_username_negative(page, config):
    page.fill(USERNAME_INPUT_LOCATOR, config["credentials"]["valid_username"])
    page.fill(PASSWORD_INPUT_LOCATOR, "")
    page.click(LOGIN_BUTTON_LOCATOR)

    assert page.is_visible(ERROR_MESSAGE_LOCATOR)

    expected_error_message = "Epic sadface: Password is required"
    actual_error_message = page.text_content(ERROR_MESSAGE_LOCATOR)

    assert expected_error_message in actual_error_message, \
    f"Expected ''{expected_error_message}, but got '{actual_error_message}"

def test_login_with_empty_username_and_empty_password_negative(page):
    page.fill(USERNAME_INPUT_LOCATOR, "        ")
    page.fill(PASSWORD_INPUT_LOCATOR, "        ")
    page.click(LOGIN_BUTTON_LOCATOR)

    assert page.is_visible(ERROR_MESSAGE_LOCATOR)
    expected_error_message = "Epic sadface: Username and password do not match any user in this service"
    actual_error_message = page.text_content(ERROR_MESSAGE_LOCATOR)

    assert expected_error_message in actual_error_message, \
    f"Expected ''{expected_error_message}, but got '{actual_error_message}"