from playwright.sync_api import expect

def testmanager_login_button(home_page):
    home_page.open()
    expect(home_page.manager_login_button).to_be_visible()