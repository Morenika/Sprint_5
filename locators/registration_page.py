from selenium.webdriver.common.by import By


class RegistrationLocators:
    # --- Кнопки на главной ---
    LOGIN_REGISTER_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")

    # --- Поля регистрации ---
    NAME_FIELD = (By.NAME, "name")
    EMAIL_FIELD = (By.NAME, "email")
    PASSWORD_FIELD = (By.NAME, "password")
    PASSWORD_REPEAT_FIELD = (By.XPATH, "//input[@type='password' and @name='submitPassword' and @placeholder='Повторите пароль']")
    SUBMIT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")

    # --- UI после успешной регистрации/логина ---
    USER_AVATAR = (By.XPATH, "//h3[contains(@class, 'profileText') and contains(text(), 'User')]")

    # --- Ошибки при регистрации ---
    EMAIL_FIELD_RED_BORDER = (By.XPATH, "//div[contains(@class, 'input_inputError') and .//input[@name='email']]")
    PASSWORD_FIELD_RED_BORDER = (By.XPATH, "//div[contains(@class, 'input_inputError') and .//input[@name='password']]")
    PASSWORD_REPEAT_FIELD_RED_BORDER = (By.XPATH, "//div[contains(@class, 'input_inputError') and .//input[@name='submitPassword']]")
    EMAIL_ERROR_MESSAGE = (By.XPATH, "//span[contains(text(), 'Ошибка')]")

    # --- Поля логина ---
    LOGIN_EMAIL_FIELD = (By.NAME, "email")
    LOGIN_PASSWORD_FIELD = (By.NAME, "password")
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Войти']")

    # --- Логаут ---
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выйти']")
