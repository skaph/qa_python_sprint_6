from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Имя
    first_name_field = (By.XPATH, "//input[contains(@placeholder, 'Имя')]")
    # Фамилия
    last_name_field = (By.XPATH, "//input[contains(@placeholder, 'Фамилия')]")
    # Адрес
    address_field = (By.XPATH, "//input[contains(@placeholder, 'Адрес')]")
    # Метро
    subway_field = (By.XPATH, "//input[@placeholder='* Станция метро']")

    subway_station = (By.XPATH, '//button[contains(@class, "select-search__option") and .//div[text()="{0}"]]')

    # Телефон
    phone_field = (By.XPATH, "//input[contains(@placeholder, 'Телефон')]")
    # Далее
    next_button = (By.XPATH, '//button[contains(text(), "Далее")]')

    # Когда привезти
    date_field = (By.XPATH, './/input[@placeholder="* Когда привезти самокат"]')
    # Календарь
    date_picker = (By.XPATH, './/div[contains(@class, "react-datepicker__day--today")]')

    # Срок аренды
    rental_period_field = (By.XPATH, '//div[@class="Dropdown-placeholder"]')
    rental_period = [By.XPATH, '//div[@class="Dropdown-option" and text()="{0}"]']

    # Цвет самоката
    black_colour = (By.ID, "black")
    grey_colour = (By.ID, "grey")

    # Комментарий для курьера
    comment_field = (By.XPATH, "//input[contains(@placeholder, 'Комментарий')]")

    # Кнопка "Заказать"
    order_button = [By.XPATH, '//div[@class="Order_Buttons__1xGrp"]/button[text()= "Заказать"]']

    # Кнопка "Да"
    yes_button = (By.XPATH, '//button[contains(@class, "Button_Button") and contains(text(), "Да")]')

    # Окно с информацией о сделанном заказе
    order_information = (By.XPATH, '//div[contains(@class,"Order_ModalHeader")]')
