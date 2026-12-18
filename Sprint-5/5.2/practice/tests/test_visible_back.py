from playwright.sync_api import expect


def test_visible_back(account_page):

    transactions_page = account_page.open_transactions()

    expect(transactions_page.back_button).to_be_visible()
