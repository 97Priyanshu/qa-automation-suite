# Test Cases

## UI Test Cases (SauceDemo)

| ID | Title | Preconditions | Steps | Expected Result | Priority |
|---|---|---|---|---|---|
| UI-01 | Valid login | User is on login page | Enter `standard_user` / `secret_sauce` and click Login | Redirected to `/inventory.html` with title `Products` | High |
| UI-02 | Invalid password login | User is on login page | Enter `standard_user` and wrong password; click Login | Error banner displays mismatch message | High |
| UI-03 | Locked-out user login | User is on login page | Enter `locked_out_user` / `secret_sauce` and click Login | Error banner displays `Sorry, this user has been locked out.` | High |
| UI-04 | Empty username validation | User is on login page | Leave username blank, enter password, click Login | Error banner displays `Username is required` | Medium |
| UI-05 | Empty password validation | User is on login page | Enter username, leave password blank, click Login | Error banner displays `Password is required` | Medium |
| UI-06 | Empty credentials validation | User is on login page | Leave both fields blank and click Login | Error banner displays `Username is required` | Medium |
| UI-07 | Logout | User is logged in | Open side menu and click `Logout` | Redirected to login page; Login button is visible | High |
| UI-08 | Add single item to cart | User is logged in on Inventory | Click `Add to cart` on Backpack | Cart badge displays `1` | High |
| UI-09 | Add multiple items to cart | User is logged in on Inventory | Add Backpack, Bike Light, and Bolt T-Shirt | Cart badge displays `3` | Medium |
| UI-10 | Remove item from inventory | 2 items added to cart | Click `Remove` on both items from Inventory | Cart badge decrements to `1`, then disappears | Medium |
| UI-11 | Sort products A to Z | User is logged in on Inventory | Select `Name (A to Z)` from sort dropdown | Product names are ordered alphabetically | Medium |
| UI-12 | Sort products Z to A | User is logged in on Inventory | Select `Name (Z to A)` from sort dropdown | Product names are ordered reverse-alphabetically | Low |
| UI-13 | Sort products Price low to high | User is logged in on Inventory | Select `Price (low to high)` from sort dropdown | Product prices are ordered ascending | Medium |
| UI-14 | Cart displays added items | 2 items added on Inventory | Click shopping cart icon | Cart page lists the exact 2 added product names | Medium |
| UI-15 | Remove item from cart page | 2 items in cart; on Cart page | Click `Remove` on Backpack | Only Bike Light remains; cart badge shows `1` | Medium |
| UI-16 | Checkout happy path | 1 item in cart; on Cart page | Click Checkout, fill customer info, Continue, Finish | Order confirmation displays `Thank you for your order!` | High |
| UI-17 | Checkout missing First Name | On Checkout Step One | Leave First Name blank, fill others, click Continue | Error displays `Error: First Name is required` | Medium |
| UI-18 | Checkout missing Last Name | On Checkout Step One | Leave Last Name blank, fill others, click Continue | Error displays `Error: Last Name is required` | Medium |
| UI-19 | Checkout missing Postal Code | On Checkout Step One | Leave Postal Code blank, fill others, click Continue | Error displays `Error: Postal Code is required` | Medium |

## API Test Cases (Restful-Booker)

| ID | Title | Preconditions | Steps | Expected Result | Priority |
|---|---|---|---|---|---|
| API-01 | Create auth token | Valid credentials configured | `POST /auth` with username & password | Status `200`; non-empty `token` string returned | High |
| API-02 | Get all bookings | API is reachable | `GET /booking` | Status `200`; non-empty list of objects with `bookingid` | High |
| API-03 | Get single booking | Booking created via fixture | `GET /booking/{id}` | Status `200`; JSON matches created booking payload | High |
| API-04 | Create booking & cleanup | Valid booking payload | `POST /booking` then `DELETE /booking/{id}` | `POST` returns `200` + `bookingid`; `DELETE` returns `201` | High |
| API-05 | Full update booking (PUT) | Booking & auth token exist | `PUT /booking/{id}` with new payload and token cookie | Status `200`; response matches full updated payload | High |
| API-06 | Partial update booking (PATCH) | Booking & auth token exist | `PATCH /booking/{id}` with partial fields and token | Status `200`; patched fields updated, others unchanged | Medium |
| API-07 | Delete booking | Booking & auth token exist | `DELETE /booking/{id}`, then `GET /booking/{id}` | `DELETE` returns `201`; subsequent `GET` returns `404` | High |
| API-08 | Non-existent booking ID | API is reachable | `GET /booking/999999999` | Status `404` | Medium |
| API-09 | Update without auth | Booking exists | `PUT /booking/{id}` without `Cookie` header | Status `403` | High |
| API-10 | Response schema & types | Booking created via fixture | `GET /booking/{id}` and validate keys/types | All required keys present with expected Python types | Medium |
| API-11 | Response time threshold | API is reachable | `GET /booking` and measure `response.elapsed` | Status `200`; response time `< 3.0s` | Medium |
