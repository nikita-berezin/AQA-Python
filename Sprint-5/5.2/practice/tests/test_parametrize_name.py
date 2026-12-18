from playwright.sync_api import expect
import pytest


@pytest.mark.parametrize("customer_name", ["Harry Potter", "Hermoine Granger"])
def test_parametrize_name(home_page, customer_login_page, customer_name):

    home_page.open()
    home_page.customer_login_page()

    account_page = customer_login_page.login_as(customer_name)
    expect(account_page.logout_button).to_be_visible
