import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.registration_page import RegistrationLocators
from locators.ad_page import AdLocators


def test_create_ad_and_verify_in_profile(driver):
    # Данные объявления
    ad_title = "Тестовое объявление"
    ad_description = "Описание товара"
    ad_price = "1 234 ₽"
    ad_city = "Москва"

    # Открываем сайт
    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    # Вход в аккаунт
    driver.find_element(*RegistrationLocators.LOGIN_REGISTER_BUTTON).click()
    driver.find_element(*RegistrationLocators.EMAIL_FIELD).send_keys("user@test.ru")
    driver.find_element(*RegistrationLocators.PASSWORD_FIELD).send_keys("Test1234!")
    driver.find_element(*RegistrationLocators.LOGIN_SUBMIT_BUTTON).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RegistrationLocators.USER_AVATAR)
    )

    # Создание объявления
    driver.find_element(*AdLocators.CREATE_AD_BUTTON).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(AdLocators.TITLE_INPUT)
    )

    driver.find_element(*AdLocators.TITLE_INPUT).send_keys(ad_title)

    desc_input = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(AdLocators.DESCRIPTION_TEXTAREA)
    )
    driver.execute_script("arguments[0].scrollIntoView(true);", desc_input)
    desc_input.send_keys(ad_description)

    driver.find_element(*AdLocators.PRICE_INPUT).send_keys("1234")
    driver.find_element(*AdLocators.CATEGORY_DROPDOWN).click()
    driver.find_element(*AdLocators.CATEGORY_OPTION).click()
    driver.find_element(*AdLocators.CONDITION_NEW_RADIO).click()
    driver.find_element(*AdLocators.CITY_DROPDOWN).click()
    driver.find_element(*AdLocators.CITY_OPTION).click()
    driver.find_element(*AdLocators.PUBLISH_BUTTON).click()

    # Переход в профиль
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RegistrationLocators.USER_AVATAR)
    )
    driver.get("https://qa-desk.stand.praktikum-services.ru/profile")

    # Поиск объявления по всем страницам
    found = False
    wait = WebDriverWait(driver, 10)

    while True:
        wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "card")))
        cards = driver.find_elements(By.CLASS_NAME, "card")

        for card in cards:
            try:
                title = card.find_element(By.CLASS_NAME, "h2").text.strip()
                city = card.find_element(By.CLASS_NAME, "h3").text.strip()
                price = card.find_elements(By.CLASS_NAME, "h2")[1].text.strip()

                if title == ad_title and city == ad_city and price == ad_price:
                    found = True
                    break
            except Exception as e:
                print("Ошибка в разборе карточки:", e)

        if found:
            break

        try:
            next_btn = driver.find_element(By.CSS_SELECTOR, ".arrowButton--right")
            is_disabled = next_btn.get_attribute("disabled") is not None
            if is_disabled:
                break
            next_btn.click()
            wait.until(EC.staleness_of(cards[0]))
        except Exception as e:
            print("Ошибка при переходе на следующую страницу:", e)
            break

    assert found, f"Объявление '{ad_title}' не найдено в профиле"
