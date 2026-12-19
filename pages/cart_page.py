from selenium.webdriver.common.by import By


class CartPage:
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BTN = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver

    def get_item_names(self):
        elements = self.driver.find_elements(*self.CART_ITEM_NAMES)
        return [el.text for el in elements]

    def click_checkout(self):
        self.driver.find_element(*self.CHECKOUT_BTN).click()