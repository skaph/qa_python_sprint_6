import allure

from selenium.webdriver.common.by import By

from locators.main_page_locators import MainPageLocators
from locators.order_page_locators import OrderPageLocators
from page_objects.base_page import BasePage


class OrderPage(BasePage):

    def select_subway_station(self, station_name):
        subway_filed = self.wait_for_element_is_visible(OrderPageLocators.subway_field)
        subway_filed.click()
        subway_filed.send_keys(station_name)

        station_locator = self.format_locators(OrderPageLocators.subway_station, station_name)
        station_element = self.wait_for_element_is_visible(station_locator)
        self.wait_for_element_is_clickable(station_element).click()

    def select_dropdown_element(self, field_locator, option_template, value):
        field = self.wait_for_element_is_clickable(field_locator)
        field.click()

        option_locator = self.format_locators(option_template, value)
        self.wait_for_element_is_clickable(option_locator).click()

    @allure.step('Заполняем форму "Для кого самокат"')
    def fill_person_data_form(self, reg_data):
        self.fill_field(OrderPageLocators.first_name_field, reg_data.get('first_name'))
        self.fill_field(OrderPageLocators.last_name_field, reg_data.get('last_name'))
        self.fill_field(OrderPageLocators.address_field, reg_data.get('address'))
        self.select_subway_station(reg_data.get('subway_station'))
        self.fill_field(OrderPageLocators.phone_field, reg_data.get('phone'))

    @allure.step('Заполняем форму "Про аренду"')
    def fill_rent_data_form(self, reg_data):
        self.fill_date(reg_data.get('date_start'))
        self.select_dropdown_element(
            OrderPageLocators.rental_period_field,
            OrderPageLocators.rental_period,
            reg_data.get('rental_period')
        )
        color_locator = (OrderPageLocators.grey_colour
                         if reg_data.get('colour') == 'черный жемчуг' else
                         OrderPageLocators.black_colour)
        self.click_on_element(color_locator)
        self.fill_field(OrderPageLocators.comment_field, reg_data.get('comment'))

    @allure.step('Установить дату проката')
    def fill_date(self, date_string):
        self.fill_field(OrderPageLocators.date_field, date_string)
        self.wait_for_element_is_clickable(OrderPageLocators.date_field)
        self.click_by_tag_name('body')

    @allure.step('Выбор срока аренды')
    def set_rental_period(self, rental_period):
        self.click_on_element(OrderPageLocators.rental_period)
        rental_period_option_locator = (
            By.XPATH,
            OrderPageLocators.rental_period[1].format(rental_period)
        )
        self.scroll_to_element(rental_period_option_locator)
        self.click_on_element(rental_period_option_locator)

    def create_order(self, locator, reg_data):
        # self.scroll_to_element(locator)
        self.click_on_element(locator)
        self.fill_person_data_form(reg_data)
        self.click_on_element(OrderPageLocators.next_button)
        self.fill_rent_data_form(reg_data)
        self.submit_order()

    @allure.step('Создание заказа по кнопке в header')
    def header_button(self, reg_data):
        self.accept_cookies()
        self.create_order(MainPageLocators.header_order_button, reg_data)

    @allure.step('Создание заказа по кнопке в разделе "Как это работает"')
    def main_button(self, reg_data):
        self.accept_cookies()
        self.scroll_down_the_page()
        self.create_order(MainPageLocators.main_order_button, reg_data)

    @allure.step('Подтверждение заказа')
    def submit_order(self):
        self.click_on_element(OrderPageLocators.order_button)
        self.click_on_element(OrderPageLocators.yes_button)

    @allure.step('Проверяем наличие окна с информацией о сделанном заказе')
    def check_order_status_window(self):
        return self.wait_for_element_is_visible(OrderPageLocators.order_information)
