from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()
    
    page.goto("https://practicetestautomation.com/practice-test-login/")

    page.fill("#username", "student")
    page.fill("#password", "Password123")
    page.click("#submit")

    # ✅ VERIFY LOGIN SUCCESS
    message = page.text_content(".post-title")
    print("Login message:", message)

    input("Press Enter to close...")
    browser.close()