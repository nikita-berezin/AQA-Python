from customer_login_page import CustomerLoginPage
from playwright.sync_api import expect

def test_logout(name_account_page, customer_login_page):

    name_account_page.logout()
   
    expect(customer_login_page.customer_select).to_be_visible