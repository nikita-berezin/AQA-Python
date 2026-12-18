from account_page import AccountPage


class CustomerLoginPage:
    def __init__(self, page):
        self.page = page

        self.customer_select = page.get_by_role('combobox')

        self.login_button = page.get_by_role(
            'button',
            name='Login',
            exact=True,
        )

    def login_as(self, customer_name):
        self.customer_select.select_option(
            label=customer_name
        )
        self.login_button.click()

        return AccountPage(self.page)