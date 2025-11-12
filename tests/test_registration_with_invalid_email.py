import pytest 
from locators.registration_page import RegistrationLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_registration_with_invalid_email(driver):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")
    driver.find_element(*RegistrationLocators.LOGIN_REGISTER_BUTTON).click()
    driver.find_element(*RegistrationLocators.NO_ACCOUNT_BUTTON).click()

    # Ввод некорректного email
    driver.find_element(*RegistrationLocators.NAME_FIELD).send_keys("User")
    driver.find_element(*RegistrationLocators.EMAIL_FIELD).send_keys("invalid_email")
    driver.find_element(*RegistrationLocators.PASSWORD_FIELD).send_keys("Test1234!")
    driver.find_element(*RegistrationLocators.PASSWORD_REPEAT_FIELD).send_keys("Test1234!")
    driver.find_element(*RegistrationLocators.SUBMIT_BUTTON).click()

    error = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(RegistrationLocators.EMAIL_ERROR_MESSAGE)
    )
    assert error.is_displayed()

    # Проверки
    assert driver.find_element(*RegistrationLocators.EMAIL_FIELD_RED_BORDER).is_displayed()
    assert driver.find_element(*RegistrationLocators.PASSWORD_FIELD_RED_BORDER).is_displayed()
    assert driver.find_element(*RegistrationLocators.PASSWORD_REPEAT_FIELD_RED_BORDER).is_displayed()
