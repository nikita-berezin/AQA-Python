from playwright.sync_api import Page, expect


URL = (
    "https://www.globalsqa.com/"
    "angularJs-protractor/BankingProject/#/login"
)


def test_deposit(page: Page):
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

    page.get_by_placeholder("amount", exact=True).fill("100")

    page.locator("form").get_by_role(
        "button",
        name="Deposit",
        exact=True,
    ).click()

    expect(
        page.get_by_text("Deposit Successful", exact=True)
    ).to_be_visible()