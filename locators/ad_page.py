from selenium.webdriver.common.by import By

class AdLocators:
    CREATE_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")

    AUTH_REQUIRED_MODAL_TITLE = (
        By.XPATH,
        "//form[contains(@class, 'popUp_shell')]//h1[contains(text(), 'Чтобы разместить объявление')]"
    )

    TITLE_INPUT = (By.NAME, "name")
    DESCRIPTION_TEXTAREA = (
    By.XPATH,
    "//textarea[@placeholder='Описание товара' and @name='description']"
)
    PRICE_INPUT = (By.NAME, "price")
    CATEGORY_DROPDOWN = (By.XPATH, "//input[@name='category']/following-sibling::button")
    CATEGORY_OPTION = (By.XPATH, "//span[text()='Книги']")
    CITY_DROPDOWN = (By.XPATH, "//input[@name='city']/following-sibling::button")
    CITY_OPTION = (By.XPATH, "//span[text()='Москва']")
    CONDITION_NEW_RADIO = (By.XPATH, "//input[@type='radio' and @value='Новый']/following-sibling::div")
    PUBLISH_BUTTON = (By.XPATH, "//button[text()='Опубликовать']")
    AD_IN_PROFILE = (By.XPATH, "//div[contains(@class, 'ad-title') and text()='Тестовое объявление']")
    from selenium.webdriver.common.by import By
    AD_IN_FEED = (By.XPATH, "//div[contains(@class, 'ad-card')]//h2[contains(text(), 'Тестовое объявление')]")

