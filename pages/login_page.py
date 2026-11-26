"""Page Object for the SauceDemo login page."""

from playwright.sync_api import Locator, Page, expect


class LoginPage:
    """Encapsulates interactions and assertions on https://www.saucedemo.com."""

    def __init__(self, page: Page, base_url: str = "https://www.saucedemo.com") -> None:
        self.page = page
        self.base_url = base_url
        self.username_input: Locator = page.locator('[data-test="username"]')
        self.password_input: Locator = page.locator('[data-test="password"]')
        self.login_button: Locator = page.locator('[data-test="login-button"]')
        self.error_banner: Locator = page.locator('[data-test="error"]')

    def open(self) -> None:
        """Navigate to the SauceDemo login page."""
        self.page.goto(self.base_url)
        expect(self.login_button).to_be_visible()

    def login(self, username: str, password: str) -> None:
        """Fill credentials and submit the login form."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def assert_error_contains(self, expected_text: str) -> None:
        """Verify the login error banner is visible and contains expected text."""
        expect(self.error_banner).to_be_visible()
        expect(self.error_banner).to_contain_text(expected_text)
