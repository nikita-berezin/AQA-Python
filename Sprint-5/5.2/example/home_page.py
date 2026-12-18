from customer_login_page import CustomerLoginPage


class HomePage:

    URL = "https://www.globalsqa.com/" "angularJs-protractor/BankingProject/#/login"

    def __init__(self, page):
        self.page = page

        self.customer_login_button = page.get_by_role(
            "button",
            name="Customer Login",
            exact=True,
        )

    def open(self):
        self.page.goto(self.URL)

    def open_customer_login(self):
        self.customer_login_button.click()
        return CustomerLoginPage(self.page)
