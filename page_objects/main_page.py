import allure
from locators.main_page_locators import MainPageLocators
from page_objects.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Клик логотипа яндекса')
    def click_logo_yandex(self):
        self.click_on_element(MainPageLocators.logo_yandex)
        # self.switch_to_tab(1)

    @allure.step('Клик логотипа самоката')
    def click_logo_scooter(self):
        self.click_on_element(MainPageLocators.logo_scooter)

    @allure.step('Клик по кнопке "Заказать" в header')
    def click_header_order_button(self):
        self.click_on_element(MainPageLocators.header_order_button)

    @allure.step('Клик по кнопке "Заказать" в разделе "Как это работает"')
    def click_main_order_button(self):
        self.click_on_element(MainPageLocators.main_order_button)

    @allure.step('Получение текста ответа на вопрос {idx}')
    def get_answer_text(self, idx):
        question = self.format_locators(MainPageLocators.question, idx)
        answer = self.format_locators(MainPageLocators.answer, idx)
        self.scroll_down_the_page()
        self.click_on_element(question)
        answer = self.wait_for_element_is_visible(answer)

        return answer.text
