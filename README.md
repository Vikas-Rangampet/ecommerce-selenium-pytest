# ShopEasy Regression Automation Framework

End-to-end UI regression automation framework built with **Python**, **Selenium WebDriver**, and **Pytest** using the **Page Object Model (POM)** design pattern against [SauceDemo](https://www.saucedemo.com).

## Key Features
- **Page Object Model (POM) + `BasePage` Inheritance:** Clean separation of locators/actions (`pages/`) and assertions (`tests/`).
- **Explicit Waits (`WebDriverWait`):** Zero `time.sleep()` calls — dynamic waiting for visibility and clickability.
- **Data-Driven Testing:** External JSON test data (`data/login_data.json`) executed via `@pytest.mark.parametrize` with readable case IDs.
- **Markers & Headless Execution:** Run targeted `@pytest.mark.smoke` or full `@pytest.mark.regression` suites locally or invisibly with `--headless`.
- **Failure Diagnostics & Reporting:** Auto-captures screenshots on failure (`.png` + Base64 embedded) inside a self-contained `reports/report.html` dashboard.
- **CI/CD Ready:** GitHub Actions pipeline runs the full headless regression suite on every push/PR and publishes the HTML report artifact.

## Project Structure
```text
shopeasy-automation/
├── .github/workflows/
│   └── ci.yml               # GitHub Actions CI pipeline
├── data/
│   └── login_data.json      # Data-driven negative login scenarios
├── pages/
│   ├── base_page.py         # Shared explicit waits and browser wrappers
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py        # Positive + 4 parametrized negative login tests
│   ├── test_inventory.py    # Price sorting (low-high, high-low) + add to cart
│   └── test_checkout.py     # E2E purchase flow + missing postal code validation
├── conftest.py              # Driver fixture, --headless CLI option, failure screenshot hook
├── pytest.ini               # Pytest config, markers, and HTML report flags
└── requirements.txt         # Pinned dependencies