import allure
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions 

from locators.main_page_locators import MainPageLocators  
from pages.base_page import BasePage
from data import TestData
from curl import main_site



class MainPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.open_url(main_site)        
        self.wait_for_element(MainPageLocators.faq_section, 50)

   
    @allure.step("Скролл до элемента/секции Вопросы о важном")
    def scroll_to_faq_section(self, timeout=10):
        self.scroll_to_element(MainPageLocators.faq_section, timeout)

 

    @allure.step("Кликнуть на элемент/вопрос с обработкой перекрытия")
    def click_on_element(self, data):
        locator = MainPageLocators.faq_question[data] 
        element = self.wait_for_element(locator, 30)
        self.wait_for_element_visible(locator, 30)
        self.execute_script("arguments[0].scrollIntoView();", element) 
        element.click() 

   
    @allure.step("Подождать прогрузки ответа")
    def wait_for_element_answer(self, data): 
        self.wait_for_element(MainPageLocators.faq_answer[data], 40)
        self.wait_for_element_visible(MainPageLocators.faq_answer[data], 40)

    @allure.step("Получить текст элемента/ответа") 
    def get_element_text(self, data):
        element = self.wait_for_element(MainPageLocators.faq_answer[data])
        return element.text