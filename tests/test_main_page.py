import allure
import pytest

from data import AccordionText, urls
from page_objects.main_page import MainPage


@allure.suite('Тестирование главной страницы')
class TestMainPage:

    @allure.title('Проверяем раздел "Вопросы о важном"')
    @pytest.mark.parametrize('idx', range(len(AccordionText.question_list)))
    def test_questions_and_answers(self, driver, idx):
        main_page = MainPage(driver)
        answer_text = AccordionText.answer_list[idx]
        answer_text = " ".join(answer_text.split())
        get_answer_text = main_page.get_answer_text(idx)
        get_answer_text = " ".join(get_answer_text.split())
        assert get_answer_text == answer_text

    @allure.title('Проверяем переход на "https://dzen.ru/" при клике на логотип Yandex')
    def test_redirect_dzen(self, driver):
        main_page = MainPage(driver)
        main_page.click_logo_yandex()
        main_page.switch_to_tab(1)
        url = main_page.get_url
        assert urls.dzen in url

    @allure.title('Проверяем переход на "https://qa-scooter.praktikum-services.ru/" при клике на логотип Самокат')
    def test_redirect_start_page(self, driver):
        main_page = MainPage(driver)
        main_page.click_logo_scooter()
        url = main_page.get_url
        assert urls.main in url
