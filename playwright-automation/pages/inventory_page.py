from pages.base_page import BasePage


class InventoryPage(BasePage):
    # locators
    INVENTORY_LIST = ".inventory_list"
    TITLE = ".title"
    CART_BADGE = ".shopping_cart_badge"
    ADD_TO_CART_BTN = "button[data-test^='add-to-cart']"
    CART_LINK = ".shopping_cart_link"
    BURGER_MENU = "#react-burger-menu-btn"
    LOGOUT_LINK = "#logout_sidebar_link"

    def is_loaded(self) -> bool:
        return self.is_visible(self.INVENTORY_LIST)

    def get_page_title(self) -> str:
        return self.get_text(self.TITLE)

    def add_first_item_to_cart(self):
        # just click the first available add to cart button
        self.page.locator(self.ADD_TO_CART_BTN).first.click()

    def get_cart_count(self) -> str:
        if self.is_visible(self.CART_BADGE):
            return self.get_text(self.CART_BADGE)
        return "0"

    def open_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.BURGER_MENU)
        self.page.locator(self.LOGOUT_LINK).click()
