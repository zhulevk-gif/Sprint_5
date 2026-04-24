from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators import MainPageLocators
from locators import LoginPageLocators


class TestAuth:

    def test_login_user(self, driver):
        driver.get("https://qa-desk.stand.praktikum-services.ru/")

        wait = WebDriverWait(driver, 10)

        wait.until(expected_conditions.element_to_be_clickable(MainPageLocators.button_login_registration)).click()
        wait.until(expected_conditions.visibility_of_element_located(LoginPageLocators.input_email)).send_keys("zhulevk777@mail.ru")
        driver.find_element(*LoginPageLocators.input_password).send_keys("Password123")
        driver.find_element(*LoginPageLocators.button_login).click()

        actual_result = wait.until(
            expected_conditions.visibility_of_element_located(MainPageLocators.user_name)
        ).text
        expected_result = "User."

        assert actual_result == expected_result

    def test_logout_user(self, driver):
        driver.get("https://qa-desk.stand.praktikum-services.ru/")

        wait = WebDriverWait(driver, 10)

        wait.until(expected_conditions.element_to_be_clickable(MainPageLocators.button_login_registration)).click()
        wait.until(expected_conditions.visibility_of_element_located(LoginPageLocators.input_email)).send_keys("zhulevk777@mail.ru")
        driver.find_element(*LoginPageLocators.input_password).send_keys("Password123")
        driver.find_element(*LoginPageLocators.button_login).click()

        wait.until(expected_conditions.element_to_be_clickable(MainPageLocators.button_logout)).click()

        actual_result = wait.until(
            expected_conditions.visibility_of_element_located(MainPageLocators.button_login_registration)
        ).text
        expected_result = "Вход и регистрация"

        assert actual_result == expected_result