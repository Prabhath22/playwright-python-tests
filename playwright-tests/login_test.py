from playwright.sync_api import sync_playwright

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()
        
        page.goto("https://practicetestautomation.com/practice-test-login/")

        page.fill("#username", "student")
        page.fill("#password", "Password123")
        page.click("#submit")

        message = page.text_content(".post-title")
        
        if "Logged In Successfully" in message:
            print("✅ Test Passed")
        else:
            print("❌ Test Failed")

        input("Press Enter to close...")
        browser.close()

test_login()