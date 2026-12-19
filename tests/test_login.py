import json
from pathlib import Path
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "login_data.json"


def load_login_data():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


@pytest.mark.smoke
@pytest.mark.regression
def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert "inventory.html" in driver.current_url
    assert inventory_page.get_title() == "Products"


@pytest.mark.regression
@pytest.mark.parametrize("test_data", load_login_data(), ids=lambda d: d["case"])
def test_invalid_login(driver, test_data):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(test_data["username"], test_data["password"])

    error = login_page.get_error_message()
    assert test_data["expected_error"] in error