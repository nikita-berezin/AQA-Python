from playwright.sync_api import Page, expect


def test_customer_selection(page: Page):
    page.goto("https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login")

    page.get_by_role(
        "button",
        name="Customer Login",
        exact=True,
    ).click()

    combobox = page.get_by_role("combobox")

    expect(combobox).to_be_visible()
    combobox.select_option(label="Harry Potter")

    expect(page.get_by_role("button", name="Login", exact=True)).to_be_visible()
    expect(page.get_by_role("button", name="Login", exact=True)).to_be_enabled()
