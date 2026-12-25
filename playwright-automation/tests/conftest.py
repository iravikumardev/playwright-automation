import pytest
from playwright.sync_api import sync_playwright
from config.settings import BASE_URL, HEADLESS, BROWSER, TIMEOUT
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.fixture(scope="session")
def browser_type_launch_args():
    return {
        "headless": HEADLESS,
        "slow_mo": 50,          # small delay so we can see what's happening when headed
    }


@pytest.fixture(scope="session")
def browser_context_args():
    return {
        "viewport": {"width": 1280, "height": 720},
        "ignore_https_errors": True,
    }


@pytest.fixture
def login_page(page):
    return LoginPage(page)


@pytest.fixture
def inventory_page(page):
    return InventoryPage(page)


# helper fixture - logs in and lands on inventory page
@pytest.fixture
def logged_in_page(page, login_page):
    login_page.open(BASE_URL)
    login_page.login("standard_user", "secret_sauce")
    page.wait_for_url("**/inventory.html")
    return page
