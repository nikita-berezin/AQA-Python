class TransactionsPage:

    def __init__(self, page):
        self.page = page

        self.back_button = page.get_by_role('button', name='Back', exact=True)