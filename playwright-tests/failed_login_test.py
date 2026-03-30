from playwright.sync_api import sync_playwright

def test_failed_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()
        
        page.goto("https://practicetestautomation.com/practice-test-login/")

        # ❌ WRONG credentials
        page.fill("#username", "wronguser")
        page.fill("#password", "wrongpass")
        page.click("#submit")

        # ✅ Check error message
        error = page.text_content("#error")
        print("Error message:", error)

        if "Your username is invalid!" in error:
            print("✅ Failed Login Test Passed")
        else:
            print("❌ Test Failed")

        input("Press Enter to close...")
        browser.close()

test_failed_login()