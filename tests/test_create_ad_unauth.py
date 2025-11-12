import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.ad_page import AdLocators
from locators.registration_page import RegistrationLocators

def test_create_ad_without_auth(driver):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    # Нажимаем кнопку "Разместить объявление"
    driver.find_element(*AdLocators.CREATE_AD_BUTTON).click()

    # Ждём появления модального окна
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(AdLocators.AUTH_REQUIRED_MODAL_TITLE)
    )

    # Проверка заголовка модального окна
    modal_title = driver.find_element(*AdLocators.AUTH_REQUIRED_MODAL_TITLE).text
    assert "Чтобы разместить объявление, авторизуйтесь" in modal_title
