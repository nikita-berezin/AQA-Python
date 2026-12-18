from playwright.sync_api import expect
from customer_login_page import CustomerLoginPage

class HomePage:

    url = "https://www.globalsqa.com/" "angularJs-protractor/BankingProject/#/login"

    def __init__(self, page):
        self.page = page

        self.manager_login_button = page.get_by_role('button', name='Bank Manager Login', exact=True)
        self.customer_login_button = page.get_by_role('button', name='Customer Login', exact=True)
    
    def open(self):
        self.page.goto(self.url)

    def customer_login_page(self):
        self.customer_login_button.click()
        return CustomerLoginPage(self.page)