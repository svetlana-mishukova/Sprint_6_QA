import os
import allure
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import Select
from locators.base_page_locators import BasePageLocators
from curl import main_site

class BasePage: 
        
    def __init__(self, driver):
        self.driver = driver
    
    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.driver.get(main_site)
        self.wait_for_element(BasePageLocators.main_header, 50)

   
    @allure.step("Подождать появления элемента")
    def wait_for_element(self, locator, timeout=30):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.visibility_of_element_located(locator))
    
    @allure.step("Проверить отображение элемента")
    def check_display_element(self, locator):
        element = self.wait_for_element(locator)
        return element.is_displayed()

    @allure.step("Проверить наличие текста в заголовке")
    def get_element_text(self, locator):
        element = self.wait_for_element(locator)
        return element.text 
    
    @allure.step("Получить текст элемента")
    def get_element_text(self, locator):
        return self.wait_for_element(locator).text
    
    @allure.step("Кликнуть на элемент")
    def click_element(self, locator):
        element = self.wait_for_element(locator)
        element.click()

    @allure.step("Ввести текст в поле")
    def send_keys_to_input(self, locator, text):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Выбрать элемент в выпадающем списке")
    def select_element(self, locator, value):
        element = self.wait_for_element(locator)
        select = Select(element)
        select.select_by_visible_text(value)

    @allure.step("Очистить поле ввода")
    def clear_input(self, locator):
        element = self.wait_for_element(locator)
        element.clear()

    @allure.step("Получить сообщение об успешном создании заказа")
    def get_success_message_order_created(self, locator, timeout=10):
        return self.get_success_message(locator, timeout)

    @allure.step("Получить текст сообщения")
    def get_success_message(self, locator, timeout=10):
        element = self.wait_for_element(locator, timeout)
        return element.text     
 

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url
        
    
    