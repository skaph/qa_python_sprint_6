import allure
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait as Wait
from selenium.webdriver.common.by import By

from data import urls
from locators.main_page_locators import MainPageLocators


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def click_on_element(self, locator):
        with allure.step(f'Клик по элементу: {locator}'):
            self.driver.find_element(*locator).click()

    def wait_for_element_is_clickable(self, locator):
        return Wait(self.driver, 10).until(ec.element_to_be_clickable(locator))

    def wait_for_element_is_visible(self, locator):
        return Wait(self.driver, 10).until(ec.visibility_of_element_located(locator))

    def wait_for_elements_is_visible(self, locator):
        return Wait(self.driver, 10).until(ec.visibility_of_all_elements_located(locator))

    @allure.step('Скролл вниз страницы')
    def scroll_down_the_page(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_to_element(self, locator):
        with allure.step(f'Скролл до элемента {locator}'):
            element = self.wait_for_element_is_visible(locator)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def switch_to_tab(self, tab_idx):
        with allure.step(f'Переход на страницу {tab_idx}'):
            Wait(self.driver, 10).until(ec.number_of_windows_to_be(2))
            self.driver.switch_to.window(self.driver.window_handles[tab_idx])
            Wait(self.driver, 10).until(ec.url_contains(urls.dzen))

    def click_by_tag_name(self, tag_name):
        with allure.step(f'Клик по элементу по тегу: {tag_name}'):
            element = self.driver.find_element(By.TAG_NAME, tag_name)
            element.click()

    @property
    def get_url(self):
        return self.driver.current_url

    def set_field_by_locator(self, locator, name):
        self.driver.find_element(*locator).send_keys(name)

    def get_text_element(self, locator):
        return self.driver.find_element(*locator).text()

    @staticmethod
    def format_locators(locator, idx):
        method, locator = locator
        locator = locator.format(idx)
        return method, locator

    def fill_field(self, locator, value):
        with allure.step(f'Заполняем значение {value}'):
            Wait(self.driver, 10).until(ec.visibility_of_element_located(locator)).send_keys(value)

    @allure.step('Принимаем cookies')
    def accept_cookies(self):
        try:
            self.click_on_element(MainPageLocators.cookie_confirm_button)
        except Exception:
            print(f"Cookie button not found")

