from locators.quote_locators import QuotesLocator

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
        return self.parent.select_one(locator).string

    @property
    def author(self):
        locator = QuotesLocator.AUTHOR
        return self.parent.select_one(locator).string

    @property
    def tags(self):
        locator = QuotesLocator.TAG
        return [e.string for e in self.parent.select_all(locator)]