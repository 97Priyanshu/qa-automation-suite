# QA Automation Suite

![CI Status](https://img.shields.io/badge/CI-GitHub%20Actions%20Pending-lightgrey)

A clean, portfolio-ready QA automation project demonstrating **UI automation**, **API testing**, and **baseline load testing** in Python. Built with maintainability, test isolation, and clear reporting in mind.

---

## What Is Tested

| Layer | Target Application | Coverage |
|---|---|---|
| **UI (E2E)** | [SauceDemo](https://www.saucedemo.com) | Login validation (valid, invalid, locked-out, empty fields), logout, add/remove cart items, cart badge count, product sorting (A–Z, Z–A, price low–high), full checkout happy path & field validation |
| **API** | [Restful-Booker](https://restful-booker.herokuapp.com) | Auth token creation, CRUD (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`), negative tests (`404`, `403`), JSON schema/type checks, response-time threshold |
| **Load** | [Restful-Booker](https://restful-booker.herokuapp.com) | Polite read-only load test (`GET /booking`, `GET /booking/{id}`, `GET /ping`) capped at 5 users for 30 seconds |

---

## Tech Stack

- **Language:** Python 3.11+
- **Test Runner & Reporting:** `pytest`, `pytest-html`
- **UI Automation:** `pytest-playwright` (Playwright for Python)
- **API Testing:** `requests`, Postman Collection v2.1
- **Load Testing:** `locust`
- **CI/CD:** GitHub Actions

---

## Project Structure

```text
qa-automation-suite/
├── .github/workflows/tests.yml       # GitHub Actions CI pipeline
├── docs/
│   ├── test-plan.md                  # Scope, approach, tools, risks, entry/exit criteria
│   ├── test-cases.md                 # Full UI & API test case matrix
│   └── bug-report-sample.md          # Sample bug report in standard QA format
├── load/
│   └── locustfile.py                 # Polite Locust load test (GET endpoints)
├── pages/                            # Page Object Model (POM) classes
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── postman/
│   └── restful-booker.postman_collection.json
├── tests/
│   ├── ui/                           # Playwright UI tests
│   │   ├── test_login.py
│   │   ├── test_inventory.py
│   │   └── test_cart_checkout.py
│   └── api/                          # Requests API tests
│       └── test_bookings.py
├── conftest.py                       # Shared fixtures & failure screenshot hook
├── pytest.ini                        # Markers, HTML report, trace/screenshot options
├── requirements.txt
└── README.md
```

---

## Setup & Run Instructions (Windows PowerShell)

### 1. Create and Activate Virtual Environment
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```
*(If PowerShell blocks script execution, run `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` once.)*

### 2. Install Dependencies & Playwright Browser
```powershell
pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
```

### 3. Run Tests
```powershell
# Run the full suite (UI headless + API) and generate report.html
pytest

# Run only UI tests
pytest -m ui

# Run UI tests in headed mode (watch the browser)
pytest -m ui --headed

# Run only API tests
pytest -m api

# Run critical-path smoke tests only
pytest -m smoke
```

### 4. Open the HTML Report
```powershell
Start-Process .\report.html
```

---

## Postman Collection

The `postman/restful-booker.postman_collection.json` file contains the core Restful-Booker requests along with automated Postman test scripts (status codes, response time `< 3000ms`, JSON field assertions, and collection variable chaining for `token` and `bookingId`).

**How to import:**
1. Open Postman and click **Import** (top-left).
2. Drag and drop `postman/restful-booker.postman_collection.json` (or browse to select it).
3. Run **Create Auth Token** first to populate `{{token}}`, then **Create Booking** to populate `{{bookingId}}`, or run the entire folder via **Collection Runner**.

---

## Load Testing with Locust

Run a polite, headless 30-second load test (5 concurrent users, ramp-up 1 user/sec) against Restful-Booker's read-only endpoints:

```powershell
locust -f load/locustfile.py --headless -u 5 -r 1 -t 30s --host https://restful-booker.herokuapp.com --html load/report.html
```

Open the generated load report:
```powershell
Start-Process .\load\report.html
```

### What Metrics to Read in the Locust Report
- **Median & 95th Percentile (p95) Response Time (ms):** Shows typical user experience vs. tail latency under load.
- **Requests/s (RPS):** Throughput handled by the server.
- **Failure %:** Any non-2xx/expected responses (should be `0%` at 5 users; spikes may indicate public dyno rate-limiting or cold starts).

---

## Key Design Decisions

- **Why Page Object Model (POM)?** Separates UI locators and page interactions (`pages/`) from test assertions (`tests/ui/`). When a selector changes, it is updated in one place instead of across dozens of tests.
- **Why Pytest Fixtures?** Centralizes browser/page setup, reusable authenticated state (`logged_in_page`), API sessions, and test-data lifecycle (`created_booking`) in `conftest.py`, eliminating duplicated setup code.
- **Why Independent Tests?** Every UI test starts from a fresh browser context, and every API test creates and deletes its own booking record. Tests can run in any order or subset (`pytest -m smoke`) without cascading failures.
- **Why Auto-Waiting & `data-test` Locators?** Playwright's `expect()` and `data-test` attributes eliminate flaky `time.sleep()` calls and brittle XPath selectors.

---

## Test Report Preview

> *Placeholder: Add a screenshot of `report.html` here after your first CI or local run (e.g., `![Test Report](docs/report-preview.png)`).*
