"""UI tests for SauceDemo shopping cart and checkout workflows."""

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage


@pytest.mark.ui
@pytest.mark.regression
def test_cart_displays_added_items(
    logged_in_page: InventoryPage,
    cart_page: CartPage,
) -> None:
    """Verify items added on the inventory page appear in the cart."""
    logged_in_page.add_item_to_cart("sauce-labs-backpack")
    logged_in_page.add_item_to_cart("sauce-labs-fleece-jacket")
    logged_in_page.open_cart()

    cart_page.assert_loaded()
    items = cart_page.get_item_names()
    assert items == ["Sauce Labs Backpack", "Sauce Labs Fleece Jacket"]


@pytest.mark.ui
@pytest.mark.regression
def test_remove_item_from_cart_page(
    logged_in_page: InventoryPage,
    cart_page: CartPage,
) -> None:
    """Verify removing an item on the cart page updates the cart contents and badge."""
    logged_in_page.add_item_to_cart("sauce-labs-backpack")
    logged_in_page.add_item_to_cart("sauce-labs-bike-light")
    logged_in_page.open_cart()

    cart_page.assert_loaded()
    cart_page.remove_item("sauce-labs-backpack")

    assert cart_page.get_item_names() == ["Sauce Labs Bike Light"]
    logged_in_page.assert_cart_badge_count(1)


@pytest.mark.ui
@pytest.mark.smoke
def test_checkout_happy_path(
    logged_in_page: InventoryPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
) -> None:
    """Verify a user can complete the full end-to-end checkout flow."""
    logged_in_page.add_item_to_cart("sauce-labs-backpack")
    logged_in_page.open_cart()

    cart_page.assert_loaded()
    cart_page.proceed_to_checkout()

    checkout_page.fill_customer_info("Priya", "Nair", "560001")
    checkout_page.finish_order()
    checkout_page.assert_order_complete()


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize(
    ("first_name", "last_name", "postal_code", "expected_error"),
    [
        ("", "Nair", "560001", "Error: First Name is required"),
        ("Priya", "", "560001", "Error: Last Name is required"),
        ("Priya", "Nair", "", "Error: Postal Code is required"),
    ],
    ids=["missing-first-name", "missing-last-name", "missing-postal-code"],
)
def test_checkout_missing_fields_shows_error(
    logged_in_page: InventoryPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
    first_name: str,
    last_name: str,
    postal_code: str,
    expected_error: str,
) -> None:
    """Verify checkout step-one validates required customer fields."""
    logged_in_page.add_item_to_cart("sauce-labs-backpack")
    logged_in_page.open_cart()
    cart_page.proceed_to_checkout()

    checkout_page.fill_customer_info(first_name, last_name, postal_code)
    checkout_page.assert_error_contains(expected_error)
