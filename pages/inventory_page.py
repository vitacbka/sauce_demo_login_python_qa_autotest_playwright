from locators import INVENTORY_LIST_LOCATOR

class InventoryPage:
    def __init__(self, page):
        self.page = page

    def is_loaded(self):
        return self.page.is_visible(INVENTORY_LIST_LOCATOR)
