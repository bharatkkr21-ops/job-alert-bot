from playwright.sync_api import sync_playwright

print("=" * 50)
print(" Finance Job Alert Bot ")
print("=" * 50)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto("https://careers.microsoft.com/us/en/search-results")

    print("Microsoft Careers opened successfully!")

    input("Press Enter to close...")

    browser.close()
