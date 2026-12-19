from selenium.webdriver.common.by import By
from pages.login_page import LoginPage


def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url
    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"