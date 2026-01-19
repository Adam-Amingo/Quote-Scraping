from selenium.webdriver.common.by import By
from typing import List
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import NoSuchElementException
from parsers.quotes import QuoteParser
from locators.quotes_page_locators import QuotesPageLocator

class QuotePage:
    def __init__(self , browser):
        self.browser = browser

    @property
    def quotes(self) -> List[QuoteParser]:
        locator = QuotesPageLocator.QUOTE
        quote_tags = self.browser.find_elements(By.CSS_SELECTOR,locator)
        return [QuoteParser(e) for e in quote_tags]
    
    @property
    def author_dropdown(self) -> Select:
        locator = QuotesPageLocator.AUTHOR_DROPDOWN
        author_dropdown = self.browser.find_element(By.CSS_SELECTOR , locator)
        return Select(author_dropdown)

    @property
    def tag_dropdown(self) -> Select:
        locator = QuotesPageLocator.TAG_DROPDOWN
        tag_dropdown = self.browser.find_element(By.CSS_SELECTOR , locator)
        return Select(tag_dropdown)
    
    @property 
    def search_button(self):
        return self.browser.find_element(By.CSS_SELECTOR , QuotesPageLocator.SEARCH_BUTTON)


    def select_author(self , author_name : str):
        self.author_dropdown.select_by_visible_text(author_name)
    
    def get_available_tags(self )-> List[str]:
        return [option.text.strip() for option in self.tag_dropdown.options]

    def select_tags(self , tag_name :str):
        self.tag_dropdown.select_by_visible_text(tag_name)
    

    def search_for_quotes(self , author_name: str , tag_name:str) -> list[QuoteParser]:
        self.select_author(author_name)
        WebDriverWait(self.browser , 10).until(
            expected_conditions.presence_of_element_located(
                (By.CSS_SELECTOR , QuotesPageLocator.TAG_DROPDOWN_VALUE_OPTION
            )
            )
        )
        try: 
            self.select_tags(tag_name)
        except NoSuchElementException:
            raise InvalidTagForAuthorError(
                f'Author `{author_name}` does not have any quote  tagged with `{tag_name}`'
            )
            
            
        self.search_button.click()
        return self.quotes


class InvalidTagForAuthorError(ValueError):
    pass


            

        