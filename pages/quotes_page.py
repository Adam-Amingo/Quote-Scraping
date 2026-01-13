from bs4 import BeautifulSoup

from parsers.quotes import QuoteParser
from locators.quotes_page_locators import QuotesPageLocator

class QuotePage:
    def __init__(self , page):
        self.soup = BeautifulSoup(page , 'html.parser')

    @property
    def quotes(self):
        locator = QuotesPageLocator.QUOTE
        quote_tags = self.soup.select(locator)
        return [QuoteParser(e) for e in quote_tags]

        