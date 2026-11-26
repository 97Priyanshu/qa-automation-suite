"""Page Object for the SauceDemo shopping cart page."""

from playwright.sync_api import Locator, Page, expect


class CartPage:
    """Encapsulates cart verification, item removal, and checkout navigation."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.title: Locator = page.locator('[data-test="title"]')
        self.cart_items: Locator = page.locator('[data-test="inventory-item"]')
        self.item_names: Locator = page.locator('[data-test="inventory-item-name"]')
        self.checkout_button: Locator = page.locator('[data-test="checkout"]')
        self.continue_shopping_button: Locator = page.locator(
            '[data-test="continue-shopping"]'
        )

    def assert_loaded(self) -> None:
        """Verify the cart page is displayed."""
        expect(self.page).to_have_url("https://www.saucedemo.com/cart.html")
        expect(self.title).to_have_text("Your Cart")

    def get_item_names(self) -> list[str]:
        """Return names of all items currently in the cart."""
        return self.item_names.all_inner_texts()

    def remove_item(self, item_slug: str) -> None:
        """Remove an item from the cart using its data-test slug."""
        self.page.locator(f'[data-test="remove-{item_slug}"]').click()

    def proceed_to_checkout(self) -> None:
        """Click the Checkout button."""
        self.checkout_button.click()
