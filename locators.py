from selenium.webdriver.common.by import By


class MainPageLocators:
    button_login_registration = (By.XPATH, "//button[text()='Вход и регистрация']")
    button_create_ad = (By.XPATH, "//button[text()='Разместить объявление']")
    button_logout = (By.XPATH, "//button[text()='Выйти']")
    user_name = (By.XPATH, "//h3[text()='User.']")


class LoginPageLocators:
    title_login = (By.XPATH, "//h1[text()='Войти']")
    input_email = (By.NAME, "email")
    input_password = (By.NAME, "password")
    button_login = (By.XPATH, "//button[@type='submit' and text()='Войти']")
    button_no_account = (By.XPATH, "//button[text()='Нет аккаунта']")


class RegistrationPageLocators:
    title_registration = (By.XPATH, "//h1[text()='Зарегистрироваться']")
    input_email = (By.NAME, "email")
    input_password = (By.NAME, "password")
    input_repeat_password = (By.NAME, "submitPassword")
    button_create_account = (By.XPATH, "//button[@type='submit' and text()='Создать аккаунт']")
    text_error = (By.XPATH, "//span[text()='Ошибка']")


class ModalLocators:
    title_auth_required = (
        By.XPATH,
        "//*[contains(text(),'Чтобы разместить объявление, авторизуйтесь')]"
    )


class CreateAdPageLocators:
    title_create_ad = (By.XPATH, "//h1[text()='Новое объявление']")
    input_name = (By.NAME, "name")
    input_description = (By.XPATH, "//textarea")
    input_price = (By.NAME, "price")

    button_category_arrow = (By.XPATH, "//input[@name='category']/following-sibling::button")
    button_city_arrow = (By.XPATH, "//input[@name='city']/following-sibling::button")

    radio_button_used_label = (By.XPATH, "//*[normalize-space()='Б/У']")
    button_publish = (By.XPATH, "//button[@type='submit' and text()='Опубликовать']")


class CategoryLocators:
    category_auto = (By.XPATH, "//button[.//span[text()='Авто']]")
    category_books = (By.XPATH, "//button[.//span[text()='Книги']]")
    category_gardening = (By.XPATH, "//button[.//span[text()='Садоводство']]")
    category_hobby = (By.XPATH, "//button[.//span[text()='Хобби']]")
    category_technology = (By.XPATH, "//button[.//span[text()='Технологии']]")


class CityLocators:
    city_moscow = (By.XPATH, "//button[.//span[text()='Москва']]")
    city_saint_petersburg = (By.XPATH, "//button[.//span[text()='Санкт-Петербург']]")
    city_novosibirsk = (By.XPATH, "//button[.//span[text()='Новосибирск']]")
    city_ekaterinburg = (By.XPATH, "//button[.//span[text()='Екатеринбург']]")
    city_nizhny_novgorod = (By.XPATH, "//button[.//span[text()='Нижний Новгород']]")
    city_kazan = (By.XPATH, "//button[.//span[text()='Казань']]")


class ProfilePageLocators:
    my_ads_title = (By.XPATH, "//*[contains(text(),'Мои объявления')]")
    created_ad_title = (By.XPATH, "//*[text()='Тестовое объявление']")
    next_page_button = (By.XPATH, "//button[not(@disabled) and .//*[name()='svg']]")