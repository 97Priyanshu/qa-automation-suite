"""Shared pytest fixtures and configuration for UI and API test suites."""

import base64
import os
from typing import Any, Generator

import pytest
import requests
from dotenv import load_dotenv
from playwright.sync_api import Page

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

load_dotenv()


# ---------------------------------------------------------------------------
# Environment / Configuration Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture(scope="session")
def ui_base_url() -> str:
    """Base URL for the SauceDemo UI application."""
    return os.getenv("UI_BASE_URL", "https://www.saucedemo.com")


@pytest.fixture(scope="session")
def sauce_credentials() -> dict[str, str]:
    """Default valid credentials for SauceDemo."""
    return {
        "username": os.getenv("SAUCE_USERNAME", "standard_user"),
        "password": os.getenv("SAUCE_PASSWORD", "secret_sauce"),
    }


@pytest.fixture(scope="session")
def api_base_url() -> str:
    """Base URL for the Restful-Booker API."""
    return os.getenv("API_BASE_URL", "https://restful-booker.herokuapp.com")


@pytest.fixture(scope="session")
def api_credentials() -> dict[str, str]:
    """Authentication credentials for Restful-Booker."""
    return {
        "username": os.getenv("API_USERNAME", "admin"),
        "password": os.getenv("API_PASSWORD", "password123"),
    }


# ---------------------------------------------------------------------------
# UI Page Object & Auth Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def login_page(page: Page, ui_base_url: str) -> LoginPage:
    """Provide a LoginPage instance."""
    return LoginPage(page, ui_base_url)


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    """Provide an InventoryPage instance."""
    return InventoryPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    """Provide a CartPage instance."""
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    """Provide a CheckoutPage instance."""
    return CheckoutPage(page)


@pytest.fixture
def logged_in_page(
    login_page: LoginPage,
    inventory_page: InventoryPage,
    sauce_credentials: dict[str, str],
) -> InventoryPage:
    """Log in as a standard user and return the loaded InventoryPage."""
    login_page.open()
    login_page.login(
        sauce_credentials["username"],
        sauce_credentials["password"],
    )
    inventory_page.assert_loaded()
    return inventory_page


# ---------------------------------------------------------------------------
# API Session & Test-Data Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture(scope="session")
def api_session() -> Generator[requests.Session, None, None]:
    """Reusable requests.Session configured with JSON headers."""
    session = requests.Session()
    session.headers.update(
        {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
    )
    yield session
    session.close()


@pytest.fixture(scope="session")
def auth_token(
    api_session: requests.Session,
    api_base_url: str,
    api_credentials: dict[str, str],
) -> str:
    """Obtain an authentication token from Restful-Booker /auth."""
    response = api_session.post(
        f"{api_base_url}/auth",
        json=api_credentials,
        timeout=15,
    )
    response.raise_for_status()
    token = response.json().get("token")
    assert token, "Auth endpoint did not return a token"
    return token


@pytest.fixture
def booking_payload() -> dict[str, Any]:
    """Return a valid, self-contained booking payload for API tests."""
    return {
        "firstname": "Aarav",
        "lastname": "Sharma",
        "totalprice": 240,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-06-01",
            "checkout": "2026-06-05",
        },
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def created_booking(
    api_session: requests.Session,
    api_base_url: str,
    auth_token: str,
    booking_payload: dict[str, Any],
) -> Generator[dict[str, Any], None, None]:
    """Create a booking before a test and clean it up afterwards."""
    response = api_session.post(
        f"{api_base_url}/booking",
        json=booking_payload,
        timeout=15,
    )
    response.raise_for_status()
    data = response.json()
    booking_id = data["bookingid"]

    yield data

    # Teardown: delete the booking if it still exists
    api_session.delete(
        f"{api_base_url}/booking/{booking_id}",
        headers={"Cookie": f"token={auth_token}"},
        timeout=15,
    )


# ---------------------------------------------------------------------------
# HTML Report Screenshot Attachment on UI Failure
# ---------------------------------------------------------------------------


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo[Any]):
    """Attach a failure screenshot to pytest-html when a Playwright test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page: Page | None = item.funcargs.get("page")
        if page is not None and not page.is_closed():
            try:
                screenshot_bytes = page.screenshot(full_page=True)
                encoded = base64.b64encode(screenshot_bytes).decode("utf-8")
                pytest_html = item.config.pluginmanager.getplugin("html")
                if pytest_html is not None:
                    extras = getattr(report, "extras", [])
                    extras.append(pytest_html.extras.image(encoded, "Failure Screenshot"))
                    report.extras = extras
            except Exception:
                # Never mask the original test failure if screenshot capture fails
                pass
