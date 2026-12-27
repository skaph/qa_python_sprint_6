import allure

from page_objects.order_page import OrderPage
from data import registration_data


@allure.suite('Тестирование страницы заказов')
class TestOrderPage:

    @allure.title('Тест создания заказа через кнопку в header')
    def test_create_order_from_header(self, driver):
        order_page = OrderPage(driver)
        reg_data = registration_data.reg_data_person[0]
        order_page.header_button(reg_data)
        assert order_page.check_order_status_window()

    @allure.title('Тест создания заказа через кнопку в разделе "Как это работает"')
    def test_create_order_from_bottom(self, driver):
        order_page = OrderPage(driver)
        reg_data = registration_data.reg_data_person[1]
        order_page.main_button(reg_data)

        assert order_page.check_order_status_window()
