from playwright.sync_api import Page, expect
from pages.home_page import HomePage

def test_search_book(page: Page):
    home = HomePage(page)
    home.open()

    home.header.search('Мастер и Маргарита')

    expect(page).to_have_url("https://www.litres.ru/search/?q=Мастер%20и%20Маргарита")