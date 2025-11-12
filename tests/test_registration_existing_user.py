import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.registration_page import RegistrationLocators

def test_registration_existing_user(driver):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    driver.find_element(*RegistrationLocators.LOGIN_REGISTER_BUTTON).click()
    driver.find_element(*RegistrationLocators.NO_ACCOUNT_BUTTON).click()

    existing_email = "user@test.ru"  # email должен быть уже зарегистрирован

    driver.find_element(*RegistrationLocators.NAME_FIELD).send_keys("User")
    driver.find_element(*RegistrationLocators.EMAIL_FIELD).send_keys(existing_email)
    driver.find_element(*RegistrationLocators.PASSWORD_FIELD).send_keys("Test1234!")
    driver.find_element(*RegistrationLocators.PASSWORD_REPEAT_FIELD).send_keys("Test1234!")

    driver.find_element(*RegistrationLocators.SUBMIT_BUTTON).click()

    # Ожидаем появления ошибки
    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RegistrationLocators.EMAIL_ERROR_MESSAGE)
    )

    # Проверяем наличие ошибок
    assert error.is_displayed()
    assert driver.find_element(*RegistrationLocators.EMAIL_FIELD_RED_BORDER).is_displayed()
    assert driver.find_element(*RegistrationLocators.PASSWORD_FIELD_RED_BORDER).is_displayed()
    assert driver.find_element(*RegistrationLocators.PASSWORD_REPEAT_FIELD_RED_BORDER).is_displayed()
