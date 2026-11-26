"""Page Object for the SauceDemo checkout flow (Step One, Two, and Complete)."""

from playwright.sync_api import Locator, Page, expect


class CheckoutPage:
    """Encapsulates checkout information form, overview, and order confirmation."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.title: Locator = page.locator('[data-test="title"]')
        self.first_name_input: Locator = page.locator('[data-test="firstName"]')
        self.last_name_input: Locator = page.locator('[data-test="lastName"]')
        self.postal_code_input: Locator = page.locator('[data-test="postalCode"]')
        self.continue_button: Locator = page.locator('[data-test="continue"]')
        self.finish_button: Locator = page.locator('[data-test="finish"]')
        self.error_banner: Locator = page.locator('[data-test="error"]')
        self.complete_header: Locator = page.locator('[data-test="complete-header"]')

    def fill_customer_info(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        """Fill checkout step-one customer information and click Continue."""
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def assert_error_contains(self, expected_text: str) -> None:
        """Verify checkout validation error banner contains expected text."""
        expect(self.error_banner).to_be_visible()
        expect(self.error_banner).to_contain_text(expected_text)

    def finish_order(self) -> None:
        """Verify checkout overview is loaded and click Finish."""
        expect(self.page).to_have_url(
            "https://www.saucedemo.com/checkout-step-two.html"
        )
        expect(self.title).to_have_text("Checkout: Overview")
        self.finish_button.click()

    def assert_order_complete(self) -> None:
        """Verify the order confirmation page is displayed."""
        expect(self.page).to_have_url(
            "https://www.saucedemo.com/checkout-complete.html"
        )
        expect(self.complete_header).to_have_text("Thank you for your order!")
