from playwright.sync_api import Page, expect


def test_transactions_navigation(page: Page):
    page.goto("https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login")

    page.get_by_role("button", name="Customer Login", exact=True).click()
    page.get_by_role("combobox").select_option(label="Harry Potter")
    page.get_by_role("button", name="Login", exact=True).click()
    page.get_by_role("button", name="Transactions", exact=True).click()

    back = page.get_by_role("button", name="Back", exact=True)

    expect(back).to_be_visible()

    back.click()

    expect(page.get_by_text("Harry Potter")).to_be_visible()
    expect(page.get_by_role("button", name="Deposit", exact=True)).to_be_visible()
    expect(page.get_by_role("button", name="Transactions", exact=True)).to_be_visible()
