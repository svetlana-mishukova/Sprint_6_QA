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

    @pytest.mark.parametrize(
        "question_number, expected_text",
        TestData.test_data_question_answer
    )

    @allure.title("Проверка работы выпадающего списка в разделе «Вопросы о важном»")
    @allure.description("Проверка отображения ответов на вопросы при клике")
    def test_faq_questions(self, main_page, question_number, expected_text):
        main_page.open_main_page()
        main_page.scroll_to_faq_section()
        main_page.click_on_element(question_number)
        main_page.wait_for_element_answer(question_number)               
        main_page.scroll_to_faq_section() 
        main_page.click_on_element(question_number)
        main_page.wait_for_element_answer(question_number)
        actual_text = main_page.get_element_text(question_number)
        
        assert actual_text == expected_text, (
            f"Текст ответа не совпадает для вопроса {question_number}. "
            f"Ожидалось: {expected_text}, получено: {actual_text}"
        )

        main_page.clear_all_cookies()