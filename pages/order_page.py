import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions 
from selenium.webdriver.common.by import By
from data import TestData

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage
from selenium.webdriver.support.ui import Select
import time
from curl import main_site


class OrderPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)
        self.metro_input = OrderPageLocators.metro

    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.open_url(main_site)   
        self.wait_for_element(OrderPageLocators.order_button_TOP, 50)

       
    ORDER_BUTTONS = {
        "top": OrderPageLocators.order_button_TOP,
        "bottom": OrderPageLocators.order_button_BOTTOM
    }     
   
    @allure.step("Скролл до элемента/точки входа в сценарий")
    def scroll_to_entry_point(self, entry_point, timeout=10):
        button_locator = self.ORDER_BUTTONS.get(entry_point)
        self.scroll_to_element(button_locator, timeout)

    @allure.step("Проверка видимости элемента")
    def is_element_visible(self, element):
        visibility = element.is_displayed() and element.size['height'] > 0 and element.size['width'] > 0
        return visibility    

    @allure.step("Начать сценарий заказа через указанную точку входа")
    def start_order_flow(self, entry_point):
        button_locator = self.ORDER_BUTTONS.get(entry_point)
        self.click_element(button_locator)

    @allure.step("Подождать прогрузки страницы 'Для кого самокат'")
    def wait_for_element_scooter(self, timeout=10):
        self.wait_for_element(OrderPageLocators.scooter, timeout)

    @allure.step("Проверить отображение заголовка страницы 'Для кого самокат'")
    def check_display_element_scooter(self):
        element = self.wait_for_element(OrderPageLocators.scooter)
        is_visible = self.is_element_visible(element)
        allure.attach(f"Элемент {OrderPageLocators.scooter} виден: {is_visible}", name="Видимость элемента")
        assert is_visible, "Заголовок 'Для кого самокат' не отображается"

    
    @allure.step("Заполнение формы 'Для кого самокат' и нажатие кнопки 'Далее'")
    def filling_first_form_data(self, test_data):
        self.click_element(OrderPageLocators.name)
        self.send_keys_to_input(OrderPageLocators.name, test_data[0])
        self.click_element(OrderPageLocators.lastname)
        self.send_keys_to_input(OrderPageLocators.lastname, test_data[1])
        self.click_element(OrderPageLocators.address)
        self.send_keys_to_input(OrderPageLocators.address, test_data[2])
        self.click_element(OrderPageLocators.metro)
        self.send_keys_to_input(OrderPageLocators.metro, test_data[3]) 
        self.click_element(OrderPageLocators.metro_options_select_station)
        self.click_element(OrderPageLocators.phone)
        self.send_keys_to_input(OrderPageLocators.phone, test_data[4])
        self.click_element(OrderPageLocators.button_NEXT)

    @allure.step("Выбрать станцию метро")
    def select_metro_station(self, test_data):
        self.click_element(OrderPageLocators.metro)
        self.send_keys_to_input(OrderPageLocators.metro, test_data[3])
        self.wait_for_element(OrderPageLocators.metro_options_select_station)
        self.click_element(OrderPageLocators.metro_options_select_station)

    @allure.step("Проверить отображение заголовка страницы 'Про аренду'")
    def check_display_element_rent(self):
        element = self.wait_for_element(OrderPageLocators.rent)
        assert self.is_element_visible(element), "Заголовок 'Про аренду' не отображается"

    @allure.step("Подождать прогрузки страницы 'Про аренду'")
    def wait_for_element_rent(self, timeout=10):
        self.wait_for_element(OrderPageLocators.rent, timeout)

    @allure.step("Проверить отображение заголовка страницы 'Про аренду'")
    def check_display_element_rent(self):
        element = self.wait_for_element(OrderPageLocators.rent)
        assert self.is_element_visible(element), "Заголовок 'Про аренду' не отображается"
    
    @allure.step("Заполнение формы 'Про аренду' и нажатие кнопки 'Заказать'")
    def filling_second_form_data(self, test_data):
        self.click_element(OrderPageLocators.date_input)
        self.send_keys_to_input(OrderPageLocators.date_input, test_data[5])
        self.click_element(OrderPageLocators.calendar_options_date_selection)
        self.click_element(OrderPageLocators.rental_period)
        self.click_element(OrderPageLocators.choose_rental_period)          
        self.click_element(OrderPageLocators.checkbox_input)
        self.click_element(OrderPageLocators.comment)
        self.send_keys_to_input(OrderPageLocators.comment, test_data[6])
        self.scroll_to_button(OrderPageLocators.button_ORDER)
        self.click_element(OrderPageLocators.button_ORDER)

    @allure.step("Выбрать срок аренды")
    def select_rental_period(self):
        self.click_element(OrderPageLocators.rental_period)
        self.wait_for_element(OrderPageLocators.choose_rental_period)
        self.click_element(OrderPageLocators.choose_rental_period)    

    @allure.step("Скролл до элемента/кнопки Заказать")
    def scroll_to_button(self, locator, timeout=10):
        self.scroll_to_element(locator, timeout)

    @allure.step("Проверка видимости кнопки Заказать")
    def is_element_visible_button(self, element):
        visibility = element.is_displayed() and element.size['height'] > 0 and element.size['width'] > 0
        return visibility
   
    @allure.step("Подождать прогрузки страницы 'Хотите оформить заказ' и нажатие кнопки 'Да'")
    def click_on_button_YES(self, timeout=10):
        self.wait_for_element(OrderPageLocators.button_YES, timeout)
        self.click_element(OrderPageLocators.button_YES)

    @allure.step("Получить сообщение об успешном создании заказа")
    def get_success_message_order_created(self, timeout=10):
        return self.get_success_message(OrderPageLocators.order_created, timeout)

    @allure.step("Нажать на логотип Самокат")
    def click_logo_scooter(self):
        self.click_element(OrderPageLocators.logo_scooter)

    @allure.step("Подождать загрузки главной страницы Самоката")
    def wait_for_home_page_load(self, timeout=50):
        self.wait_for_element(OrderPageLocators.home_page, timeout)

    @allure.step("Переключиться на новое окно")
    def switch_to_new_window(self):
        current_window = self.get_current_window_handle()
        self.wait_for_window_count(2, 10)
        windows = self.get_window_handles()
        self.switch_to_window(windows[1])
        return current_window

    @allure.step("Вернуться в исходное окно")
    def switch_back_to_original_window(self, original_window):
        self.close_current_window()
        self.switch_to_window(original_window)
        
    @allure.step("Проверить работу логотипа Яндекса")
    def check_yandex_logo(self):
        self.click_logo_yandex()
        original_window = self.switch_to_new_window()
        self.wait_for_dzen_page_load(timeout=60)
        current_url = self.get_current_url()
        self.switch_back_to_original_window(original_window)
        return current_url 

    @allure.step("Нажать на логотип Яндекс на главной странице Яндекс Самокат")
    def click_logo_yandex(self):
        self.click_element(OrderPageLocators.logo_Yandex)
    
    @allure.step("Подождать загрузки страницы Дзен")
    def wait_for_dzen_page_load(self, timeout=60):
        self.wait_for_element(OrderPageLocators.dzen, timeout) 

    @allure.step("Очистить поля формы")
    def clear_form_fields(self):
        self.clear_input(OrderPageLocators.name)
        self.clear_input(OrderPageLocators.lastname)
        self.clear_input(OrderPageLocators.address)
        self.clear_input(OrderPageLocators.metro)
        self.clear_input(OrderPageLocators.phone)
        self.clear_input(OrderPageLocators.comment)
