from playwright.sync_api import Page


class Header:
    def __init__(self, page: Page):
        self.page = page
        self.search_input = page.get_by_test_id("search__input")
        self.search_button = page.get_by_test_id("search__button")

    def search(self, query: str):
        self.search_input.fill(query)
        self.search_button.click()