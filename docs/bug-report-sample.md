# Sample Bug Report

> **Note:** This bug report documents an intentional defect present on SauceDemo's `problem_user` test account, formatted as a standard QA bug report sample.

---

**Bug ID:** BUG-001  
**Title:** All product cards display the same placeholder image (`sl-404.jpg`) when logged in as `problem_user`  
**Severity:** Major  
**Priority:** Medium  
**Status:** Open  
**Environment:**
- **URL:** `https://www.saucedemo.com/inventory.html`
- **Browser:** Chromium (Playwright) / Windows 11
- **Account:** `problem_user`

## Preconditions
1. Navigate to `https://www.saucedemo.com`.

## Steps to Reproduce
1. Enter `problem_user` in the Username field.
2. Enter `secret_sauce` in the Password field.
3. Click the **Login** button.
4. Observe the product images on the **Products** inventory page.

## Expected Result
Each product card (e.g., *Sauce Labs Backpack*, *Sauce Labs Bike Light*, *Sauce Labs Fleece Jacket*) should display its own unique product image matching the item title.

## Actual Result
Every product card renders the exact same image (`/static/media/sl-404.168b1cce.jpg`), causing visual mismatch between product titles and thumbnails.

## Attachments / Evidence
- Reproducible 100% of the time with `problem_user` (does not occur with `standard_user`).
