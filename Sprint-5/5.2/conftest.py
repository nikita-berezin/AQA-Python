import pytest
from home_page import HomePage

@pytest.fixture
def account_page(page):
    home_page = HomePage(page)
    home_page.open()
    login_page = home_page.open_customer_login()
    return login_page.login_as('Harry Potter')