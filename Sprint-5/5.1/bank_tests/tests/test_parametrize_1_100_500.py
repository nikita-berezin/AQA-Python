import pytest
from playwright.sync_api import Page, expect


URL = (
    "https://www.globalsqa.com/"
    "angularJs-protractor/BankingProject/#/login"
)


@pytest.mark.parametrize("amount", [1, 100, 500])
def test_deposit_with_different_amounts(page: Page, amount):
    page.goto(URL)

    page.get_by_role(
        "button",
        name="Customer Login",
        exact=True,
    ).click()

    page.get_by_role("combobox").select_option(
        label="Harry Potter"
    )

    page.get_by_role(
        "button",
        name="Login",
        exact=True,
    ).click()

    page.get_by_role(
        "button",
        name="Deposit",
        exact=True,
    ).click()

    page.get_by_placeholder("amount", exact=True).fill(str(amount))

    page.locator("form").get_by_role(
        "button",
        name="Deposit",
        exact=True,
    ).click()

    expect(
        page.get_by_text("Deposit Successful", exact=True)
    ).to_be_visible()

    page.screenshot(path="bank.png", full_page=True)