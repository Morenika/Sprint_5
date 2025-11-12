import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.registration_page import RegistrationLocators


def test_user_logout(driver):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    # Логин
    driver.find_element(*RegistrationLocators.LOGIN_REGISTER_BUTTON).click()
    driver.find_element(*RegistrationLocators.LOGIN_EMAIL_FIELD).send_keys("user@test.ru")
    driver.find_element(*RegistrationLocators.LOGIN_PASSWORD_FIELD).send_keys("Test1234!")
    driver.find_element(*RegistrationLocators.LOGIN_SUBMIT_BUTTON).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RegistrationLocators.USER_AVATAR)
    )

    # Логаут
    driver.find_element(*RegistrationLocators.LOGOUT_BUTTON).click()

    # Проверка, что кнопка "Вход и регистрация" снова на месте
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RegistrationLocators.LOGIN_REGISTER_BUTTON)
    )

    assert driver.find_element(*RegistrationLocators.LOGIN_REGISTER_BUTTON).is_displayed()
