"""UI tests for SauceDemo authentication and logout flows."""

import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.smoke
def test_valid_login(
    login_page: LoginPage,
    inventory_page: InventoryPage,
    sauce_credentials: dict[str, str],
) -> None:
    """Verify a standard user can log in and reach the inventory page."""
    login_page.open()
    login_page.login(sauce_credentials["username"], sauce_credentials["password"])
    inventory_page.assert_loaded()


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize(
    ("username", "password", "expected_error"),
    [
        (
            "standard_user",
            "wrong_password",
            "Username and password do not match any user in this service",
        ),
        (
            "locked_out_user",
            "secret_sauce",
            "Sorry, this user has been locked out.",
        ),
        (
            "",
            "secret_sauce",
            "Username is required",
        ),
        (
            "standard_user",
            "",
            "Password is required",
        ),
        (
            "",
            "",
            "Username is required",
        ),
    ],
    ids=[
        "invalid-password",
        "locked-out-user",
        "empty-username",
        "empty-password",
        "empty-credentials",
    ],
)
def test_invalid_login_validation(
    login_page: LoginPage,
    username: str,
    password: str,
    expected_error: str,
) -> None:
    """Verify appropriate error messages for invalid, locked, and empty credentials."""
    login_page.open()
    login_page.login(username, password)
    login_page.assert_error_contains(expected_error)


@pytest.mark.ui
@pytest.mark.smoke
def test_logout(logged_in_page: InventoryPage, login_page: LoginPage) -> None:
    """Verify a logged-in user can log out and return to the login screen."""
    logged_in_page.logout()
    expect(login_page.login_button).to_be_visible()
    expect(login_page.page).to_have_url("https://www.saucedemo.com/")
