from playwright.sync_api import Page, expect


def test_change_deposit_amount(page: Page):
    page.goto("https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login")

    page.get_by_role("button", name="Customer Login", exact=True).click()
    page.get_by_role("combobox").select_option(label="Harry Potter")
    page.get_by_role("button", name="Login", exact=True).click()
    page.get_by_role("button", name="Deposit", exact=True).click()

    amount = page.get_by_placeholder("amount")
    amount.fill("100")

    expect(amount).to_have_value("100")

    amount.fill("")
    amount.fill("250")

    expect(amount).to_have_value("250")
