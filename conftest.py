from pytest import fixture
from selenium import webdriver

from data import urls


@fixture
def driver():
    firefox_options = webdriver.FirefoxOptions()
    firefox_options.add_argument('--headless')
    driver = webdriver.Firefox(options=firefox_options)
    driver.set_window_size(1920, 1080)
    driver.get(urls.main)
    yield driver
    driver.quit()
