from playwright.sync_api import expect


def test_deposit(account_page):
    account_page.deposit(100)
    expect(account_page.deposit_success_message).to_be_visible()
