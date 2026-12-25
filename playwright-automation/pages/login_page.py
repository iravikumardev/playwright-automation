from pages.base_page import BasePage


class LoginPage(BasePage):
    # locators
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MSG = "[data-test='error']"

    def open(self, base_url: str):
        self.navigate(base_url)

    def login(self, username: str, password: str):
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MSG)

    def is_error_displayed(self) -> bool:
        return self.is_visible(self.ERROR_MSG)
