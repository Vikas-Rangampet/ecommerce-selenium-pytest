import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.smoke
@pytest.mark.regression
def test_end_to_end_purchase(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    assert "Sauce Labs Backpack" in cart_page.get_item_names()
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_shipping_info("John", "Doe", "12345")
    checkout_page.finish_order()

    assert "checkout-complete.html" in driver.current_url
    assert checkout_page.get_confirmation_message() == "Thank you for your order!"


@pytest.mark.regression
def test_checkout_missing_postal_code(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_shipping_info("John", "Doe", "")

    assert "Postal Code is required" in checkout_page.get_error_message()