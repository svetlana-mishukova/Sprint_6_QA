from selenium.webdriver.common.by import By
import allure
import pytest
from data import TestData

class OrderPageLocators:
    order_button_TOP = (By.XPATH, "//div[@class='Header_Nav__AGCXC']/button[@class='Button_Button__ra12g' and text()='Заказать']")
    order_button_BOTTOM = (By.XPATH, "//button[text()='Заказать']")
    scooter = (By.XPATH, "//input[contains(@class, 'Input_Input__1iN_Z') and @placeholder='* Имя']")
    name = (By.XPATH, "//input[contains(@class, 'Input_Input__1iN_Z') and @placeholder='* Имя']")
    lastname = (By.XPATH, "//input[contains(@class, 'Input_Input__1iN_Z') and @placeholder='* Фамилия']")
    address = (By.XPATH, "//input[contains(@class, 'Input_Input__1iN_Z') and @placeholder='* Адрес: куда привезти заказ']")
    metro = (By.XPATH, "//input[@class='select-search__input' and @placeholder='* Станция метро']")
    metro_options_select_station = (By.XPATH, "//button[@tabindex='-1' and @value='3' and .//div[text()='Преображенская площадь']]")
    station_locator = (By.XPATH, "//div[contains(@class, 'select-option') and text()='Черкизовская']")
    phone = (By.XPATH, "//input[contains(@class, 'Input_Input__1iN_Z') and @placeholder='* Телефон: на него позвонит курьер']")
    button_NEXT = (By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and text()='Далее']")

    rent = (By.XPATH, "//div[@class='Order_Header__BZXOb' and text()='Про аренду']")
    date_input = (By.XPATH, "//input[@type='text' and @placeholder='* Когда привезти самокат' and contains(@class, 'Input_Input__1iN_Z')]")
    calendar_options_date_selection = (By.XPATH, "//div[@class='react-datepicker__day react-datepicker__day--014 react-datepicker__day--selected' and text()='14']")
    rental_period = (By.XPATH, ".//div[text()='* Срок аренды']")
    choose_rental_period = (By.XPATH, "//div[@class='Dropdown-option' and text()='трое суток']")
    checkbox_input = (By.XPATH, "//input[@id='black' and @class='Checkbox_Input__14A2w' and @type='checkbox']")
    comment = (By.XPATH, "//input[contains(@class, 'Input_Input__1iN_Z') and @placeholder='Комментарий для курьера']")
    button_ORDER = (By.XPATH, "//div[@class='Order_Buttons__1xGrp']/button[text()='Заказать']")
    button_YES = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Да']")
    order_created =  (By.XPATH, "//div[@class='Order_ModalHeader__3FDaJ' and text()='Заказ оформлен']")
    logo_scooter = (By.XPATH, "//img[@src='/assets/scooter.svg' and @alt='Scooter']")
    home_page = (By.XPATH, "//div[@class='Home_Header__iJKdX']")
    logo_Yandex = (By.XPATH, "//a[@href='//yandex.ru' and @class='Header_LogoYandex__3TSOI']")
    dzen = (By.XPATH, "//*[local-name()='svg' and contains(@class, 'dzen-layout--desktop-base-header__logo-2H') and contains(@class, 'dzen-layout--desktop-base-header__isMorda-2n')]")