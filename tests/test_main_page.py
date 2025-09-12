import sys; print(sys.path)

import pytest
import allure
from pages.main_page import MainPage
from data import TestData

import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from pages.main_page import MainPage


class TestMainPage:

    @allure.title("Проверка первого вопроса: Сколько это стоит? И как оплатить?")
    @allure.description("Проверка отображения ответа по 1 вопросу")
    def test_question_1(self, main_page):
        main_page.scroll_to_element() 
        main_page.click_on_element(1)
        main_page.wait_for_element_answer(1)
        expected_text = TestData.test_data_question_answer[0][1]
        assert main_page.get_element_text(1) == expected_text

    @allure.title("Проверка второго вопроса: Хочу сразу несколько самокатов! Так можно?")
    @allure.description("Проверка отображения ответа по 2 вопросу")
    def test_question_2(self, main_page):
        main_page.scroll_to_element()
        main_page.click_on_element(2)
        main_page.wait_for_element_answer(2)
        expected_text = TestData.test_data_question_answer[1][1]
        assert main_page.get_element_text(2) == expected_text

    @allure.title("Проверка третьего вопроса: Как рассчитывается время аренды?")
    @allure.description("Проверка отображения ответа по 3 вопросу")
    def test_question_3(self, main_page):
        main_page.scroll_to_element()
        main_page.click_on_element(3)
        main_page.wait_for_element_answer(3)
        expected_text = TestData.test_data_question_answer[2][1]
        assert main_page.get_element_text(3) == expected_text

    @allure.title("Проверка четвертого вопроса: Можно ли заказать самокат прямо на сегодня?")
    @allure.description("Проверка отображения ответа по 4 вопросу")
    def test_question_4(self, main_page):
        main_page.scroll_to_element()
        main_page.click_on_element(4)
        main_page.wait_for_element_answer(4)
        expected_text = TestData.test_data_question_answer[3][1]
        assert main_page.get_element_text(4) == expected_text

    @allure.title("Проверка пятого вопроса: Можно ли продлить заказ или вернуть самокат раньше?")
    @allure.description("Проверка отображения ответа по 5 вопросу")
    def test_question_5(self, main_page):
        main_page.scroll_to_element()
        main_page.click_on_element(5)
        main_page.wait_for_element_answer(5)
        expected_text = TestData.test_data_question_answer[4][1]
        assert main_page.get_element_text(5) == expected_text

    @allure.title("Проверка шестого вопроса: Вы привозите зарядку вместе с самокатом?")
    @allure.description("Проверка отображения ответа по 6 вопросу")
    def test_question_6(self, main_page):
        main_page.scroll_to_element()
        main_page.click_on_element(6)
        main_page.wait_for_element_answer(6)
        expected_text = TestData.test_data_question_answer[5][1]
        assert main_page.get_element_text(6) == expected_text

    @allure.title("Проверка седьмого вопроса: Можно ли отменить заказ?") 
    @allure.description("Проверка отображения ответа по 7 вопросу") 
    def test_question_7(self, main_page): 
        main_page.scroll_to_element()
        main_page.click_on_element(7)
        main_page.wait_for_element_answer(7) 
        expected_text = TestData.test_data_question_answer[6][1] 
        assert main_page.get_element_text(7) == expected_text   

    @allure.title("Проверка восьмого вопроса: Я жизу за МКАДом, привезёте?") 
    @allure.description("Проверка отображения ответа по 8 вопросу") 
    def test_question_8(self, main_page): 
        main_page.scroll_to_element()
        main_page.click_on_element(8)
        main_page.wait_for_element_answer(8) 
        expected_text = TestData.test_data_question_answer[7][1] 
        assert main_page.get_element_text(8) == expected_text