from playwright.sync_api import expect

def test_Hermoine_Granger(home_page, customer_login_page, account_page):

    home_page.open()
    home_page.customer_login_page()
    customer_login_page.login_as('Hermoine Granger')

    expect(account_page.logout_button).to_be_visible()