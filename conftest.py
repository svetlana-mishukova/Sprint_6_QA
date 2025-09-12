import os
import sys
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from pages.main_page import MainPage
from pages.order_page import OrderPage



@pytest.fixture(scope="function")
def browser():
    options = Options()
    options.add_argument("--width=1920")
    options.add_argument("--height=1080")
    options.add_argument("--disable-extensions")  
    options.add_argument("--disable-gpu") 
    options.add_argument("--no-sandbox")
   #options.add_argument("--headless") 
    driver = webdriver.Firefox(options=options)
    driver.implicitly_wait(60)
    yield driver
    driver.quit()
   

@pytest.fixture
def main_page(browser):
    page = MainPage(browser)
    page.open_main_page()
    return page

@pytest.fixture
def order_page(browser):
    return OrderPage(browser)

