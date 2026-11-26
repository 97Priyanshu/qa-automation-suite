"""Page Object for the SauceDemo inventory (products) page."""

from playwright.sync_api import Locator, Page, expect


class InventoryPage:
    """Encapsulates product browsing, sorting, cart actions, and logout."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.title: Locator = page.locator('[data-test="title"]')
        self.inventory_items: Locator = page.locator('[data-test="inventory-item"]')
        self.item_names: Locator = page.locator('[data-test="inventory-item-name"]')
        self.item_prices: Locator = page.locator('[data-test="inventory-item-price"]')
        self.sort_select: Locator = page.locator('[data-test="product-sort-container"]')
        self.cart_badge: Locator = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_link: Locator = page.locator('[data-test="shopping-cart-link"]')
        self.menu_button: Locator = page.get_by_role("button", name="Open Menu")
        self.logout_link: Locator = page.locator('[data-test="logout-sidebar-link"]')

    def assert_loaded(self) -> None:
        """Verify the inventory page is displayed."""
        expect(self.page).to_have_url("https://www.saucedemo.com/inventory.html")
        expect(self.title).to_have_text("Products")

    def add_item_to_cart(self, item_slug: str) -> None:
        """Click 'Add to cart' for a product by its SauceDemo data-test slug."""
        self.page.locator(f'[data-test="add-to-cart-{item_slug}"]').click()

    def remove_item_from_cart(self, item_slug: str) -> None:
        """Click 'Remove' for a product by its SauceDemo data-test slug."""
        self.page.locator(f'[data-test="remove-{item_slug}"]').click()

    def assert_cart_badge_count(self, expected_count: int) -> None:
        """Assert the shopping cart badge shows the expected item count (or is hidden when 0)."""
        if expected_count == 0:
            expect(self.cart_badge).to_be_hidden()
        else:
            expect(self.cart_badge).to_be_visible()
            expect(self.cart_badge).to_have_text(str(expected_count))

    def sort_by(self, option_value: str) -> None:
        """Select a sort option by value: 'az', 'za', 'lohi', or 'hilo'."""
        self.sort_select.select_option(option_value)

    def get_item_names(self) -> list[str]:
        """Return all visible product names in display order."""
        return self.item_names.all_inner_texts()

    def get_item_prices(self) -> list[float]:
        """Return all visible product prices as floats in display order."""
        raw_prices = self.item_prices.all_inner_texts()
        return [float(price.replace("$", "")) for price in raw_prices]

    def open_cart(self) -> None:
        """Navigate to the shopping cart page."""
        self.cart_link.click()

    def logout(self) -> None:
        """Open the side menu and click Logout."""
        self.menu_button.click()
        expect(self.logout_link).to_be_visible()
        self.logout_link.click()
