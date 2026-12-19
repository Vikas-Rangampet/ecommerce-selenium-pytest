import os
from datetime import datetime
from pathlib import Path
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run Chrome in headless mode (no visible browser window)",
    )


@pytest.fixture
def driver(request):
    headless = request.config.getoption("--headless")
    options = Options()
    options.add_argument("--incognito")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-features=PasswordLeakDetection")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )

    if headless:
        options.add_argument("--headless=new")

    browser = webdriver.Chrome(options=options)
    if not headless and not os.environ.get("CI"):
        browser.maximize_window()

    yield browser
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            screenshots_dir = Path("screenshots")
            screenshots_dir.mkdir(exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_name = item.name.replace("[", "_").replace("]", "")
            file_path = screenshots_dir / f"{safe_name}_{timestamp}.png"
            driver.save_screenshot(str(file_path))

            pytest_html = item.config.pluginmanager.getplugin("html")
            if pytest_html:
                extras = getattr(report, "extras", [])
                screenshot_b64 = driver.get_screenshot_as_base64()
                extras.append(pytest_html.extras.png(screenshot_b64))
                report.extras = extras