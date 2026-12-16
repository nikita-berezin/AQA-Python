from playwright.sync_api import Page, expect


def test_customer_logout(page: Page):
    page.goto("https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login")

    page.get_by_role("button", name="Customer Login", exact=True).click()
    page.get_by_role("combobox").select_option(label="Harry Potter")
    page.get_by_role("button", name="Login", exact=True).click()

    expect(page.get_by_role("button", name="Logout", exact=True)).to_be_visible()

    logout = page.get_by_role("button", name="Logout", exact=True)
    logout.click()

    expect(page.get_by_role("combobox")).to_be_visible()
    expect(logout).to_be_hidden()


