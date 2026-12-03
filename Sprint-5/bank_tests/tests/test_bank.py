from playwright.sync_api import Page, expect

URL = "https://www.globalsqa.com/" "angularJs-protractor/BankingProject/#/login"


def test_debug_login(page: Page):
    page.goto(URL)

    page.get_by_role(
        "button",
        name="Customer Login",
        exact=True,
    ).click()

    # page.pause()

    page.get_by_role("combobox").select_option(label="Harry Potter")
