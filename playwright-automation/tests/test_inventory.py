import pytest
from config.settings import BASE_URL


@pytest.mark.smoke
def test_add_item_to_cart(logged_in_page, inventory_page):
    """After login, add one item and check cart badge"""
    inventory_page.add_first_item_to_cart()
    assert inventory_page.get_cart_count() == "1"


@pytest.mark.regression
def test_logout(logged_in_page, inventory_page, login_page, page):
    """Logout should bring us back to login page"""
    inventory_page.logout()
    page.wait_for_url(BASE_URL + "/")
    # login button should be visible again
    assert login_page.is_visible(login_page.LOGIN_BUTTON)
