from playwright.sync_api import Page, expect


URL = (
    "https://www.globalsqa.com/"
    "angularJs-protractor/BankingProject/#/login"
)


def test_customer_login(page: Page):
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

    expect(
        page.get_by_text("Harry Potter", exact=True)
    ).to_be_visible()

    expect(
        page.get_by_role("button", name="Logout", exact=True)
    ).to_be_visible()