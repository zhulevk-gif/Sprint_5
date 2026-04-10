from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators import MainPageLocators
from locators import LoginPageLocators
from locators import ModalLocators
from locators import CreateAdPageLocators
from locators import CategoryLocators
from locators import CityLocators
from locators import ProfilePageLocators


class TestAds:

    def get_created_ad(self, driver):
        for _ in range(10):
            ads = driver.find_elements(*ProfilePageLocators.created_ad_title)
            if ads:
                return ads[0]

            next_buttons = driver.find_elements(*ProfilePageLocators.next_page_button)
            if next_buttons:
                next_buttons[-1].click()
            else:
                return None

        return None

    def test_create_ad_unauthorized_user(self, driver):
        driver.get("https://qa-desk.stand.praktikum-services.ru/")
        wait = WebDriverWait(driver, 10)

        wait.until(
            expected_conditions.element_to_be_clickable(
                MainPageLocators.button_create_ad
            )
        ).click()

        actual_result = wait.until(
            expected_conditions.visibility_of_element_located(
                ModalLocators.title_auth_required
            )
        ).text
        expected_result = "Чтобы разместить объявление, авторизуйтесь"

        assert actual_result == expected_result

    def test_create_ad_authorized_user(self, driver):
        driver.get("https://qa-desk.stand.praktikum-services.ru/")
        wait = WebDriverWait(driver, 10)

        wait.until(
            expected_conditions.element_to_be_clickable(
                MainPageLocators.button_login_registration
            )
        ).click()
        wait.until(
            expected_conditions.visibility_of_element_located(
                LoginPageLocators.input_email
            )
        ).send_keys("zhulevk777@mail.ru")
        driver.find_element(*LoginPageLocators.input_password).send_keys("Password123")
        driver.find_element(*LoginPageLocators.button_login).click()

        wait.until(
            expected_conditions.visibility_of_element_located(
                MainPageLocators.user_name
            )
        )
        wait.until(
            expected_conditions.element_to_be_clickable(
                MainPageLocators.button_create_ad
            )
        ).click()

        wait.until(
            expected_conditions.visibility_of_element_located(
                CreateAdPageLocators.input_name
            )
        ).send_keys("Тестовое объявление")

        wait.until(
            expected_conditions.element_to_be_clickable(
                CreateAdPageLocators.button_category_arrow
            )
        ).click()
        wait.until(
            expected_conditions.element_to_be_clickable(
                CategoryLocators.category_auto
            )
        ).click()

        wait.until(
            expected_conditions.element_to_be_clickable(
                CreateAdPageLocators.button_city_arrow
            )
        ).click()
        wait.until(
            expected_conditions.element_to_be_clickable(
                CityLocators.city_moscow
            )
        ).click()

        wait.until(
            expected_conditions.visibility_of_element_located(
                CreateAdPageLocators.input_description
            )
        ).send_keys("Описание товара")
        wait.until(
            expected_conditions.visibility_of_element_located(
                CreateAdPageLocators.input_price
            )
        ).send_keys("7000")

        wait.until(
            expected_conditions.element_to_be_clickable(
                CreateAdPageLocators.radio_button_used_label
            )
        ).click()
        wait.until(
            expected_conditions.element_to_be_clickable(
                CreateAdPageLocators.button_publish
            )
        ).click()

        driver.get("https://qa-desk.stand.praktikum-services.ru/profile")

        wait.until(
            expected_conditions.visibility_of_element_located(
                ProfilePageLocators.my_ads_title
            )
        )

        created_ad = self.get_created_ad(driver)

        actual_result = created_ad.text if created_ad else ""
        expected_result = "Тестовое объявление"

        assert actual_result == expected_result