from transactions_page import TransactionsPage

class AccountPage:

    def __init__(self, page):
        self.page = page

        self.logout_button = page.get_by_role("button", name="Logout", exact=True)

        self.home_button = page.get_by_role("button", name="Home", exact=True)

        self.deposit_tab = page.get_by_role("button", name="Deposit", exact=True)

        self.transactions_button = page.get_by_role("button", name="Transactions", exact=True)
        
        self.amount_input = page.get_by_placeholder("amount", exact=True)

        self.deposit_submit_button = page.locator('button[type="submit"]')

        self.deposit_success_message = page.get_by_text(
            "Deposit Successful",
            exact=True,
        )

    def deposit(self, amount):
        self.deposit_tab.click()
        self.amount_input.fill(str(amount))
        self.deposit_submit_button.click()

    def logout(self):
        self.logout_button.click()

    def open_transactions(self):
        self.transactions_button.click()
        return TransactionsPage(self.page)