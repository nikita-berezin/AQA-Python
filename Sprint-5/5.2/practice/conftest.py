import pytest

from home_page import HomePage
from account_page import AccountPage
from customer_login_page import CustomerLoginPage
from transactions_page import TransactionsPage

@pytest.fixture
def name_account_page(page):
    home_page = HomePage(page)
    home_page.open()
    login_page = home_page.customer_login_page()
    return login_page.login_as('Harry Potter')

@pytest.fixture
def home_page(page):
    return HomePage(page)

@pytest.fixture
def account_page(page):
    return AccountPage(page)

@pytest.fixture
def customer_login_page(page):
    return  CustomerLoginPage(page)

@pytest.fixture
def transactions_page(page):
    return  TransactionsPage(page)



