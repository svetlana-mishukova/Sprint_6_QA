from selenium.webdriver.common.by import By
import allure
import pytest

class MainPageLocators:
    faq_section = (By.XPATH, "//div[@class='Home_FAQ__3uVm4']")
    faq_question = {
        1: [By.XPATH, "//div[@id='accordion__heading-0']/parent::div"],
        2: [By.XPATH, "//div[@id='accordion__heading-1']/parent::div"],
        3: [By.XPATH, "//div[@id='accordion__heading-2']/parent::div"],
        4: [By.XPATH, "//div[@id='accordion__heading-3']/parent::div"],
        5: [By.XPATH, "//div[@id='accordion__heading-4']/parent::div"],
        6: [By.XPATH, "//div[@id='accordion__heading-5']/parent::div"],
        7: [By.XPATH, "//div[@id='accordion__heading-6']/parent::div"],
        8: [By.XPATH, "//div[@id='accordion__heading-7']/parent::div"]
    }

    faq_answer = {
        1: (By.XPATH, "//div[@id='accordion__panel-0']"),
        2: (By.XPATH, "//div[@id='accordion__panel-1']"),
        3: (By.XPATH, "//div[@id='accordion__panel-2']"),
        4: (By.XPATH, "//div[@id='accordion__panel-3']"),
        5: (By.XPATH, "//div[@id='accordion__panel-4']"),
        6: (By.XPATH, "//div[@id='accordion__panel-5']"),
        7: (By.XPATH, "//div[@id='accordion__panel-6']"),
        8: (By.XPATH, "//div[@id='accordion__panel-7']"),
     }
    
    