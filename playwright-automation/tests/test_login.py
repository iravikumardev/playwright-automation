import pytest
from config.settings import BASE_URL, USERNAME, PASSWORD


@pytest.mark.smoke
def test_successful_login(login_page, inventory_page, page):
    """Valid credentials should take us to inventory page"""
    login_page.open(BASE_URL)
    login_page.login(USERNAME, PASSWORD)

    # wait till inventory page loads
    page.wait_for_url("**/inventory.html")
    assert inventory_page.is_loaded()
    assert inventory_page.get_page_title() == "Products"


@pytest.mark.regression
def test_login_with_invalid_password(login_page):
    """Wrong password should show error"""
    login_page.open(BASE_URL)
    login_page.login(USERNAME, "wrong_password")

    assert login_page.is_error_displayed()
    error = login_page.get_error_message()
    assert "Username and password do not match" in error


@pytest.mark.regression
def test_login_with_empty_fields(login_page):
    """Empty username/password should show required field error"""
    login_page.open(BASE_URL)
    login_page.login("", "")

    assert login_page.is_error_displayed()
    assert "Username is required" in login_page.get_error_message()
