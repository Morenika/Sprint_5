import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.registration_page import RegistrationLocators


def test_user_login(driver):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    # Нажимаем "Вход и регистрация"
    driver.find_element(*RegistrationLocators.LOGIN_REGISTER_BUTTON).click()

    # Вводим существующие логин и пароль
    driver.find_element(*RegistrationLocators.EMAIL_FIELD).send_keys("user@test.ru")
    driver.find_element(*RegistrationLocators.PASSWORD_FIELD).send_keys("Test1234!")

    # Нажимаем "Войти"
    driver.find_element(*RegistrationLocators.LOGIN_SUBMIT_BUTTON).click()

    # Ждём появления аватара пользователя
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RegistrationLocators.USER_AVATAR)
    )

    # Проверяем, что отобразилось имя "User"
    user_info = driver.find_element(*RegistrationLocators.USER_AVATAR).text
    assert "User" in user_info
