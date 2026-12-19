import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.mark.regression
def test_sort_price_low_to_high(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.sort_by("lohi")

    prices = inventory_page.get_item_prices()
    assert len(prices) > 0
    assert prices == sorted(prices)


@pytest.mark.smoke
@pytest.mark.regression
def test_add_backpack_to_cart(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()

    assert inventory_page.get_cart_count() == "1"


@pytest.mark.regression
def test_sort_price_high_to_low(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.sort_by("hilo")

    prices = inventory_page.get_item_prices()
    assert len(prices) > 0
    assert prices == sorted(prices, reverse=True)