import pytest

from playwright.sync_api import Page, expect


@pytest.mark.parametrize("number", ["10", "50", "200"])
def test_deposit_amounts(page: Page, number):
    page.goto(
        "https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login")

    page.get_by_role("button", name="Customer Login", exact=True).click()
    page.get_by_role("combobox").select_option(label="Harry Potter")
    page.get_by_role("button", name="Login", exact=True).click()
    page.get_by_role("button", name="Deposit", exact=True).click()

    amount = page.get_by_placeholder("amount")
    amount.fill(number)

    page.locator("form").get_by_role("button", name="Deposit", exact=True).click()
    expect(page.get_by_text("Deposit Successful", exact=True)).to_have_text(
        "Deposit Successful"
    )

    page.wait_for_timeout(2000) # Сайт сильно глючил. Пришлось добавить задержку между тестами. 