from playwright.sync_api import expect

def test_fill50(account_page):

    account_page.deposit(50)
    expect(account_page.deposit_success_message).to_have_text('Deposit Successful')