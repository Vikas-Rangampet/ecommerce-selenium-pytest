from selenium.webdriver.common.by import By
from pages.login_page import LoginPage


def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url
    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"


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
    login_page.login("standard_user","")

    error = login_page.get_error_message()
    assert "Password is required" in error