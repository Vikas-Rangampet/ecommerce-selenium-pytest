from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BTN = (By.ID, "checkout")

    def get_item_names(self):
        elements = self.find_all(self.CART_ITEM_NAMES)
        return [el.text for el in elements]

    def click_checkout(self):
        self.click(self.CHECKOUT_BTN)