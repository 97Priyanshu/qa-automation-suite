# Test Plan — QA Automation Suite

## 1. Objective
Validate the core functional workflows, data integrity, error handling, and baseline latency of two public practice applications:
- **UI Target:** [SauceDemo](https://www.saucedemo.com) (e-commerce storefront)
- **API Target:** [Restful-Booker](https://restful-booker.herokuapp.com) (hotel booking REST API)

## 2. Scope

### In Scope
- **UI Functional & E2E Testing (SauceDemo):**
  - Authentication (valid login, invalid password, locked-out user, empty field validation, logout)
  - Product inventory browsing and sorting (A–Z, Z–A, Price low–high)
  - Shopping cart management (add/remove items, cart badge count)
  - Checkout workflow (happy path completion and required-field validation)
- **API Functional & Contract Testing (Restful-Booker):**
  - Token generation (`POST /auth`)
  - Full CRUD lifecycle (`GET`, `POST`, `PUT`, `PATCH`, `DELETE` on `/booking`)
  - Negative testing (`404` on non-existent ID, `403` on unauthenticated write)
  - JSON schema/type checks and response-time threshold validation
- **Baseline Load Testing (Restful-Booker):**
  - Low-concurrency read-only traffic (`GET /booking`, `GET /booking/{id}`, `GET /ping`) using Locust (max 5 users, 30 seconds).

### Out of Scope
- Stress/soak testing or high-concurrency load against public shared servers
- Cross-browser visual pixel-diffing (CI targets headless Chromium)
- Security penetration testing or payment gateway integration
- Intentional defect accounts on SauceDemo (`problem_user`, `error_user`) beyond documenting sample bugs

## 3. Test Approach
- **UI:** Page Object Model (POM) in Python with Playwright's auto-waiting and `expect()` assertions. Tests are tagged with `@pytest.mark.ui`, `smoke`, or `regression`.
- **API:** Independent tests using `requests.Session` and `pytest` fixtures that create and clean up their own booking records.
- **Reporting:** Self-contained HTML report (`report.html`) via `pytest-html`, with automatic screenshot and Playwright trace capture on UI failure.

## 4. Tools & Environment
| Category | Tool |
|---|---|
| Language & Runner | Python 3.11+, `pytest` |
| UI Automation | `pytest-playwright` (Chromium) |
| API Automation | `requests`, Postman |
| Load Testing | `locust` |
| Reporting | `pytest-html`, Playwright Trace Viewer |
| CI/CD | GitHub Actions (`ubuntu-latest`) |

## 5. Entry & Exit Criteria
- **Entry Criteria:** Target URLs are reachable; Python virtual environment and dependencies (`requirements.txt`, Chromium browser) are installed.
- **Exit Criteria:** All `smoke` and `regression` tests pass without unexpected flakiness; `report.html` is generated; any failures have attached screenshots/traces triaged.

## 6. Risks & Mitigation
| Risk | Mitigation |
|---|---|
| Public practice APIs may experience cold starts or shared data mutations | Tests create isolated data via fixtures, clean up after themselves, and use sensible timeouts (15s). |
| Public demo UI changes or rate-limiting | Use stable `data-test` locators and avoid unnecessary parallel browser hammering. |
