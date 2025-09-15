import pytest
import allure

from data import TestData

from pages.order_page import OrderPage
from pages.base_page import BasePage
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from locators.order_page_locators import OrderPageLocators 
import time

class TestOrderScooter:     

    @allure.title("Заказ самоката") 
    @allure.description("Проверка позитивного сценария с двумя наборами данных для заказа самоката")
    @pytest.mark.parametrize(
        "test_data, entry_point", 
        [
            (TestData.test_data_user_1, "top"),
            (TestData.test_data_user_1, "bottom"),
            (TestData.test_data_user_2, "top"),
            (TestData.test_data_user_2, "bottom")
        ]
    ) 

    def test_order_flow(self, browser, test_data, entry_point): 
        order_page = OrderPage(browser)
        order_page.open_main_page()  
        order_page.start_order_flow(entry_point)
      
        order_page.check_display_element_scooter()
        order_page.wait_for_element_scooter(timeout=30)  
        order_page.filling_first_form_data(test_data)
        order_page.wait_for_element_rent(timeout=30)
        order_page.check_display_element_rent()
        order_page.filling_second_form_data(test_data)        
        order_page.click_on_button_YES()
        assert "Заказ оформлен" in order_page.get_success_message_order_created()
        

    @allure.title("Логотип «Самокат»")
    @allure.description("Проверить: если нажать на логотип «Самоката», попадёшь на главную страницу Самоката")
    def test_logo_scooter(self, browser):
        order_page = OrderPage(browser)
        order_page.open_main_page()
        order_page.click_logo_scooter()
        order_page.wait_for_home_page_load(timeout=60)
        text = order_page.get_element_text(OrderPageLocators.home_page)
        first_line = text.split('\n')[0]
        assert first_line == 'Самокат'

    @allure.title("Логотип «Яндекс")
    @allure.description("Проверить: если нажать на логотип Яндекса, в новом окне через редирект откроется главная страница Дзена")
    def test_logo_yandex(self, browser): 
        order_page = OrderPage(browser)
        order_page.open_main_page()
        current_url = order_page.check_yandex_logo()
        assert 'https://dzen.ru/?yredirect=true' in current_url



       
