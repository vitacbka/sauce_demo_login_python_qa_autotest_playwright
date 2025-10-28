from locators import USERNAME_INPUT_LOCATOR, PASSWORD_INPUT_LOCATOR, LOGIN_BUTTON_LOCATOR
from pages.inventory_page import InventoryPage

class LoginPage:
    def __init__(self, page):
        self.page = page

    def login(self, username, password):
        self.page.find_element(USERNAME_INPUT_LOCATOR).send_keys(username)
        self.page.find_element(PASSWORD_INPUT_LOCATOR).send_keys(password)
        self.page.find_element(LOGIN_BUTTON_LOCATOR).click()
        return InventoryPage(self.page)

