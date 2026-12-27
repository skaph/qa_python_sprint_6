from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопка "Заказать" (header)
    header_order_button = (
        By.XPATH,
        '//div[contains(@class, "Header_Nav")]//button[contains(text(), "Заказать")]'
    )

    # Кнопка "Заказать" (раздел "Как это работает")
    main_order_button = (
        By.XPATH,
        '//div[contains(@class, "Home_FinishButton")]//button[contains(text(), "Заказать")]'
    )

    # Кнопка принятия cookie "Да все привыкли".
    cookie_confirm_button = (
        By.XPATH,
        '//button[@id="rcc-confirm-button" and contains(@class, "App_CookieButton")]'
    )

    # Логотип Самокат
    logo_scooter = (By.XPATH, ".//*[@alt='Scooter']")

    # Логотип Яндекс
    logo_yandex = (By.XPATH, ".//*[@alt='Yandex']")

    # Блок "Вопросы о важном"
    question = (By.XPATH, "//div[@id='accordion__heading-{0}']")
    answer = (By.XPATH, "//div[@id='accordion__panel-{0}']")
