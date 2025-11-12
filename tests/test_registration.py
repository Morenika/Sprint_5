import pytest
import uuid
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from locators.registration_page import RegistrationLocators


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless")  
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    yield driver
    driver.quit()


def test_success_registration(driver):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    # Кликаем "Вход и регистрация" и "Нет аккаунта"
    driver.find_element(*RegistrationLocators.LOGIN_REGISTER_BUTTON).click()
    driver.find_element(*RegistrationLocators.NO_ACCOUNT_BUTTON).click()

    # Генерируем уникальный email
    email = f"user_{uuid.uuid4().hex[:6]}@test.ru"

    # Заполняем форму
    driver.find_element(*RegistrationLocators.NAME_FIELD).send_keys("User")
    driver.find_element(*RegistrationLocators.EMAIL_FIELD).send_keys(email)
    driver.find_element(*RegistrationLocators.PASSWORD_FIELD).send_keys("Test1234!")
    driver.find_element(*RegistrationLocators.PASSWORD_REPEAT_FIELD).send_keys("Test1234!")

    # Отправляем форму
    driver.find_element(*RegistrationLocators.SUBMIT_BUTTON).click()

    # Ждём появления блока с именем пользователя (аватар)
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RegistrationLocators.USER_AVATAR)
    )

    user_info = driver.find_element(*RegistrationLocators.USER_AVATAR).text
    assert "User" in user_info
