"""from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert "inventory.html" in driver.current_url
    assert inventory_page.get_title() == "Products"


def test_invalid_password(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "wrong_password")

    error = login_page.get_error_message()
    assert "Username and password do not match" in error


def test_locked_out_user(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")

    error = login_page.get_error_message()
    assert "Sorry, this user has been locked out" in error


def test_empty_username(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("", "secret_sauce")

    error = login_page.get_error_message()
    assert "Username is required" in error


def test_empty_password(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "")

    error = login_page.get_error_message()
    assert "Password is required" in error


    #@pytest.mark.parametrize function 
    #Right now, tests/test_login.py has 4 nearly identical negative tests (test_invalid_password, test_locked_out_user, test_empty_username, test_empty_password). Every single one runs the exact same 4 lines of code—only the inputs and expected error message change.
#In Step 8, we move all test inputs into a clean data/login_data.json file and replace those 4 functions with one smart test function."""


#####################new code##############################################

import json
from pathlib import Path
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "login_data.json"


def load_login_data():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert "inventory.html" in driver.current_url
    assert inventory_page.get_title() == "Products"


@pytest.mark.parametrize("test_data", load_login_data(), ids=lambda d: d["case"])
def test_invalid_login(driver, test_data):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(test_data["username"], test_data["password"])

    error = login_page.get_error_message()
    assert test_data["expected_error"] in error