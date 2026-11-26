"""UI tests for SauceDemo product inventory, sorting, and cart badge behavior."""

import pytest

from pages.inventory_page import InventoryPage


@pytest.mark.ui
@pytest.mark.smoke
def test_add_single_item_to_cart(logged_in_page: InventoryPage) -> None:
    """Verify adding one product displays '1' on the shopping cart badge."""
    logged_in_page.add_item_to_cart("sauce-labs-backpack")
    logged_in_page.assert_cart_badge_count(1)


@pytest.mark.ui
@pytest.mark.regression
def test_add_multiple_items_updates_badge_count(
    logged_in_page: InventoryPage,
) -> None:
    """Verify adding multiple products increments the cart badge accurately."""
    logged_in_page.add_item_to_cart("sauce-labs-backpack")
    logged_in_page.add_item_to_cart("sauce-labs-bike-light")
    logged_in_page.add_item_to_cart("sauce-labs-bolt-t-shirt")
    logged_in_page.assert_cart_badge_count(3)


@pytest.mark.ui
@pytest.mark.regression
def test_remove_item_from_inventory_updates_badge(
    logged_in_page: InventoryPage,
) -> None:
    """Verify removing an item from the inventory page updates and hides the badge."""
    logged_in_page.add_item_to_cart("sauce-labs-backpack")
    logged_in_page.add_item_to_cart("sauce-labs-bike-light")
    logged_in_page.assert_cart_badge_count(2)

    logged_in_page.remove_item_from_cart("sauce-labs-backpack")
    logged_in_page.assert_cart_badge_count(1)

    logged_in_page.remove_item_from_cart("sauce-labs-bike-light")
    logged_in_page.assert_cart_badge_count(0)


@pytest.mark.ui
@pytest.mark.regression
def test_sort_products_a_to_z(logged_in_page: InventoryPage) -> None:
    """Verify sorting by Name (A to Z) orders product titles alphabetically."""
    logged_in_page.sort_by("az")
    names = logged_in_page.get_item_names()
    assert names == sorted(names), f"Expected A-Z order, got {names}"


@pytest.mark.ui
@pytest.mark.regression
def test_sort_products_z_to_a(logged_in_page: InventoryPage) -> None:
    """Verify sorting by Name (Z to A) orders product titles reverse-alphabetically."""
    logged_in_page.sort_by("za")
    names = logged_in_page.get_item_names()
    assert names == sorted(names, reverse=True), f"Expected Z-A order, got {names}"


@pytest.mark.ui
@pytest.mark.regression
def test_sort_products_price_low_to_high(logged_in_page: InventoryPage) -> None:
    """Verify sorting by Price (low to high) orders prices in ascending order."""
    logged_in_page.sort_by("lohi")
    prices = logged_in_page.get_item_prices()
    assert prices == sorted(prices), f"Expected ascending prices, got {prices}"
