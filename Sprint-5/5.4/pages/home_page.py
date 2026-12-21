from playwright.sync_api import Page
from components.header import Header

class HomePage:
    URL = 'https://www.litres.ru/'
    
    def __init__(self, page: Page):
        self.page = page
        self.header = Header(page)


    def open(self):
        self.page.goto(self.URL)
