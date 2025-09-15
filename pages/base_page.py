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

    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)    
    
    @allure.step("Открыть URL")
    def open_url(self, url):
        self.driver.get(url)

    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.driver.get(main_site)
        self.wait_for_element(BasePageLocators.main_header, 50)

    @allure.step("Ожидать исчезновения элемента")
    def wait_for_element_disappear(self, locator, timeout=30):
        WebDriverWait(self.driver, timeout).until_not(expected_conditions.presence_of_element_located(locator))

    @allure.step("Подождать появления элемента")
    def wait_for_element(self, locator, timeout=30):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.visibility_of_element_located(locator))

    @allure.step("Ожидать кликабельность элемента")
    def wait_for_element_clickable(self, locator, timeout=30):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.element_to_be_clickable(locator))

      
    @allure.step("Проверить отображение элемента")
    def is_element_visible(self, element):
        return element.is_displayed() and element.size['height'] > 0 and element.size['width'] > 0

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

    @allure.step("Скролл до элемента/кнопки")
    def scroll_to_element(self, locator, timeout=10):
        element = self.wait_for_element(locator, timeout)
        self.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
        assert self.is_element_visible(element), "Элемент не стал видимым после скролла"

    @allure.step("Ожидать исчезновения перекрывающего элемента")
    def wait_for_overlay_dismiss(self, locator, timeout=10):
        self.wait_for_element_disappear(locator, timeout)

    @allure.step("Ожидать видимости элемента")
    def wait_for_element_visible(self, locator, timeout=30):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.visibility_of_element_located(locator))
    
    @allure.step("Ожидать исчезновения элемента")
    def wait_for_element_disappear(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until_not(expected_conditions.presence_of_element_located(locator))   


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
 
    @allure.step("Получить текущий handle окна")
    def get_current_window_handle(self):
        return self.driver.current_window_handle

    @allure.step("Дождаться определенного количества окон")
    def wait_for_window_count(self, count, timeout): 
        WebDriverWait(self.driver, timeout).until(lambda driver: len(driver.window_handles) == count)

    @allure.step("Получить все handles окон")
    def get_window_handles(self):
        return self.driver.window_handles
    
    @allure.step("Закрыть текущее окно")
    def close_current_window(self):
        self.driver.close()

    @allure.step("Переключиться на указанное окно")
    def switch_to_window(self, handle):
        self.driver.switch_to.window(handle)
        
    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url
        
    
    @allure.step("Очистить все cookie")
    def clear_all_cookies(self):
        self.driver.delete_all_cookies()