"""API tests for the Restful-Booker service (https://restful-booker.herokuapp.com)."""

from typing import Any

import pytest
import requests

MAX_RESPONSE_TIME_SECONDS = 3.0


@pytest.mark.api
@pytest.mark.smoke
def test_create_auth_token(
    api_session: requests.Session,
    api_base_url: str,
    api_credentials: dict[str, str],
) -> None:
    """Verify POST /auth returns HTTP 200 and a non-empty token."""
    response = api_session.post(
        f"{api_base_url}/auth",
        json=api_credentials,
        timeout=15,
    )
    assert response.status_code == 200
    body = response.json()
    assert "token" in body
    assert isinstance(body["token"], str) and len(body["token"]) > 0


@pytest.mark.api
@pytest.mark.smoke
def test_get_all_bookings(
    api_session: requests.Session,
    api_base_url: str,
) -> None:
    """Verify GET /booking returns a non-empty list of booking IDs."""
    response = api_session.get(f"{api_base_url}/booking", timeout=15)
    assert response.status_code == 200
    bookings = response.json()
    assert isinstance(bookings, list)
    assert len(bookings) > 0
    assert "bookingid" in bookings[0]
    assert isinstance(bookings[0]["bookingid"], int)


@pytest.mark.api
@pytest.mark.smoke
def test_get_single_booking(
    api_session: requests.Session,
    api_base_url: str,
    created_booking: dict[str, Any],
) -> None:
    """Verify GET /booking/{id} returns the expected booking details."""
    booking_id = created_booking["bookingid"]
    expected = created_booking["booking"]

    response = api_session.get(f"{api_base_url}/booking/{booking_id}", timeout=15)
    assert response.status_code == 200
    assert response.json() == expected


@pytest.mark.api
@pytest.mark.smoke
def test_create_booking_and_cleanup(
    api_session: requests.Session,
    api_base_url: str,
    auth_token: str,
    booking_payload: dict[str, Any],
) -> None:
    """Verify POST /booking creates a record and returns a bookingid."""
    response = api_session.post(
        f"{api_base_url}/booking",
        json=booking_payload,
        timeout=15,
    )
    assert response.status_code == 200
    body = response.json()
    assert "bookingid" in body and isinstance(body["bookingid"], int)
    assert body["booking"] == booking_payload

    # Clean up created test record
    cleanup = api_session.delete(
        f"{api_base_url}/booking/{body['bookingid']}",
        headers={"Cookie": f"token={auth_token}"},
        timeout=15,
    )
    assert cleanup.status_code == 201


@pytest.mark.api
@pytest.mark.regression
def test_full_update_booking_put(
    api_session: requests.Session,
    api_base_url: str,
    auth_token: str,
    created_booking: dict[str, Any],
) -> None:
    """Verify PUT /booking/{id} replaces all fields of an existing booking."""
    booking_id = created_booking["bookingid"]
    updated_payload = {
        "firstname": "Rohan",
        "lastname": "Verma",
        "totalprice": 450,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-07-10",
            "checkout": "2026-07-15",
        },
        "additionalneeds": "Late Checkout",
    }

    response = api_session.put(
        f"{api_base_url}/booking/{booking_id}",
        json=updated_payload,
        headers={"Cookie": f"token={auth_token}"},
        timeout=15,
    )
    assert response.status_code == 200
    assert response.json() == updated_payload


@pytest.mark.api
@pytest.mark.regression
def test_partial_update_booking_patch(
    api_session: requests.Session,
    api_base_url: str,
    auth_token: str,
    created_booking: dict[str, Any],
) -> None:
    """Verify PATCH /booking/{id} updates only the specified fields."""
    booking_id = created_booking["bookingid"]
    patch_payload = {
        "totalprice": 320,
        "additionalneeds": "Airport Pickup",
    }

    response = api_session.patch(
        f"{api_base_url}/booking/{booking_id}",
        json=patch_payload,
        headers={"Cookie": f"token={auth_token}"},
        timeout=15,
    )
    assert response.status_code == 200
    body = response.json()
    assert body["totalprice"] == 320
    assert body["additionalneeds"] == "Airport Pickup"
    assert body["firstname"] == created_booking["booking"]["firstname"]


@pytest.mark.api
@pytest.mark.regression
def test_delete_booking(
    api_session: requests.Session,
    api_base_url: str,
    auth_token: str,
    created_booking: dict[str, Any],
) -> None:
    """Verify DELETE /booking/{id} removes the booking (Restful-Booker returns 201)."""
    booking_id = created_booking["bookingid"]

    delete_response = api_session.delete(
        f"{api_base_url}/booking/{booking_id}",
        headers={"Cookie": f"token={auth_token}"},
        timeout=15,
    )
    assert delete_response.status_code == 201

    get_response = api_session.get(
        f"{api_base_url}/booking/{booking_id}",
        timeout=15,
    )
    assert get_response.status_code == 404


@pytest.mark.api
@pytest.mark.regression
def test_get_nonexistent_booking_returns_404(
    api_session: requests.Session,
    api_base_url: str,
) -> None:
    """Verify GET /booking/{invalid_id} returns HTTP 404 Not Found."""
    response = api_session.get(f"{api_base_url}/booking/999999999", timeout=15)
    assert response.status_code == 404


@pytest.mark.api
@pytest.mark.regression
def test_update_booking_without_auth_returns_403(
    api_session: requests.Session,
    api_base_url: str,
    created_booking: dict[str, Any],
) -> None:
    """Verify PUT /booking/{id} without an auth cookie returns HTTP 403 Forbidden."""
    booking_id = created_booking["bookingid"]
    response = api_session.put(
        f"{api_base_url}/booking/{booking_id}",
        json=created_booking["booking"],
        timeout=15,
    )
    assert response.status_code == 403


@pytest.mark.api
@pytest.mark.regression
def test_booking_response_schema_and_types(
    api_session: requests.Session,
    api_base_url: str,
    created_booking: dict[str, Any],
) -> None:
    """Verify GET /booking/{id} adheres to expected JSON keys and value types."""
    booking_id = created_booking["bookingid"]
    response = api_session.get(f"{api_base_url}/booking/{booking_id}", timeout=15)
    assert response.status_code == 200

    data = response.json()
    required_keys = {
        "firstname",
        "lastname",
        "totalprice",
        "depositpaid",
        "bookingdates",
    }
    assert required_keys.issubset(data.keys())
    assert isinstance(data["firstname"], str)
    assert isinstance(data["lastname"], str)
    assert isinstance(data["totalprice"], int)
    assert isinstance(data["depositpaid"], bool)
    assert isinstance(data["bookingdates"], dict)
    assert {"checkin", "checkout"}.issubset(data["bookingdates"].keys())


@pytest.mark.api
@pytest.mark.regression
def test_get_bookings_response_time_within_threshold(
    api_session: requests.Session,
    api_base_url: str,
) -> None:
    """Verify GET /booking responds within the configured latency threshold."""
    response = api_session.get(f"{api_base_url}/booking", timeout=15)
    assert response.status_code == 200
    elapsed = response.elapsed.total_seconds()
    assert elapsed < MAX_RESPONSE_TIME_SECONDS, (
        f"Response took {elapsed:.2f}s, exceeding {MAX_RESPONSE_TIME_SECONDS}s"
    )
