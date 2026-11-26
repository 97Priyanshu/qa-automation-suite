"""Polite Locust load test for Restful-Booker read-only endpoints.

Run headless (max 5 users, 30 seconds) and export an HTML report:
    locust -f load/locustfile.py --headless -u 5 -r 1 -t 30s --host https://restful-booker.herokuapp.com --html load/report.html
"""

import random

from locust import HttpUser, between, task


class RestfulBookerUser(HttpUser):
    """Simulates a light read-only user querying Restful-Booker endpoints."""

    wait_time = between(1, 3)
    booking_ids: list[int] = []

    def on_start(self) -> None:
        """Fetch an initial list of booking IDs to sample from."""
        response = self.client.get("/booking", name="GET /booking (seed)")
        if response.status_code == 200:
            data = response.json()
            self.booking_ids = [item["bookingid"] for item in data[:20] if "bookingid" in item]

    @task(3)
    def get_all_bookings(self) -> None:
        """Fetch all booking IDs."""
        self.client.get("/booking", name="GET /booking")

    @task(2)
    def get_single_booking(self) -> None:
        """Fetch a single booking by ID if IDs were seeded."""
        if not self.booking_ids:
            return
        booking_id = random.choice(self.booking_ids)
        self.client.get(
            f"/booking/{booking_id}",
            name="GET /booking/{id}",
        )

    @task(1)
    def health_check(self) -> None:
        """Hit the lightweight /ping health-check endpoint."""
        with self.client.get("/ping", name="GET /ping", catch_response=True) as resp:
            if resp.status_code == 201:
                resp.success()
            else:
                resp.failure(f"Expected 201 from /ping, got {resp.status_code}")
