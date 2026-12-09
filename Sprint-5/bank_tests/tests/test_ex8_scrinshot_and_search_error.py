from playwright.sync_api import Page, expect


def test_scrinshot_and_search_error(page: Page):
    page.goto("https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login")

    page.get_by_role("button", name="Customer Login", exact=True).click()
    page.get_by_role("combobox").select_option(label="Harry Potter")
    page.get_by_role("button", name="Login", exact=True).click()

    expect(page.get_by_text("Harry Potter")).to_be_visible()
    page.screenshot(path="account.png")