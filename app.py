import requests

from pages.quotes_page import QuotePage, InvalidTagForAuthorError
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

chrome_options = Options()
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--start-maximized")
# chrome_options.add_argument("--headless") # Uncomment if you don't want a window opening
chrome_options.add_experimental_option("detach", True)

try:
    author = input("Enter the author you'd like quotes from: ")
    tags = input('Enter your tag: ')

    driver = webdriver.Chrome(options=chrome_options)

    driver.get("http://quotes.toscrape.com/search.aspx")
    page = QuotePage(driver)

    print(page.search_for_quotes(author , tags))
except InvalidTagForAuthorError as e :
    print(e)
except Exception as e :
    print(e)
    print('An unknown error occured. Please try again')

