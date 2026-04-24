import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators import MainPageLocators
from locators import LoginPageLocators
from locators import RegistrationPageLocators


class TestRegistration:

    def test_register_new_user(self, driver):
        driver.get("https://qa-desk.stand.praktikum-services.ru/")

        wait = WebDriverWait(driver, 10)
        email = f"student{int(time.time())}@mail.ru"

        wait.until(expected_conditions.element_to_be_clickable(MainPageLocators.button_login_registration)).click()
        wait.until(expected_conditions.element_to_be_clickable(LoginPageLocators.button_no_account)).click()

        wait.until(expected_conditions.visibility_of_element_located(RegistrationPageLocators.input_email)).send_keys(email)
        driver.find_element(*RegistrationPageLocators.input_password).send_keys("Password123")
        driver.find_element(*RegistrationPageLocators.input_repeat_password).send_keys("Password123")
        driver.find_element(*RegistrationPageLocators.button_create_account).click()

        actual_result = wait.until(
            expected_conditions.visibility_of_element_located(MainPageLocators.user_name)
        ).text
        expected_result = "User."

        assert actual_result == expected_result

    def test_register_with_invalid_email(self, driver):
        driver.get("https://qa-desk.stand.praktikum-services.ru/")

        wait = WebDriverWait(driver, 10)

        wait.until(expected_conditions.element_to_be_clickable(MainPageLocators.button_login_registration)).click()
        wait.until(expected_conditions.element_to_be_clickable(LoginPageLocators.button_no_account)).click()

        wait.until(expected_conditions.visibility_of_element_located(RegistrationPageLocators.input_email)).send_keys("12345")
        driver.find_element(*RegistrationPageLocators.button_create_account).click()

        actual_result = wait.until(
            expected_conditions.visibility_of_element_located(RegistrationPageLocators.text_error)
        ).text
        expected_result = "Ошибка"

        assert actual_result == expected_result
        