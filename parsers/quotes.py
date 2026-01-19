from locators.quote_locators import QuotesLocator
from selenium.webdriver.common.by import By

class QuoteParser:
    """
    Given one of the specific quote divs , find out 
    the data about the quote
    """

    def __init__(self , parent):
        self.parent = parent

    def __repr__(self):
        return f"<Quote {self.content} by {self.author}>"

    @property
    def content(self):
        locator = QuotesLocator.CONTENT
        return self.parent.find_element(By.CSS_SELECTOR ,locator).text

    @property
    def author(self):
        locator = QuotesLocator.AUTHOR_LOCATOR
        return self.parent.find_element(By.CSS_SELECTOR ,locator).text

    @property
    def tags(self):
        locator = QuotesLocator.TAG
        return self.parent.find_elements(By.CSS_SELECTOR ,locator)