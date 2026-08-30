import pytest
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait
from locators import TestLocators
from conftest import driver
from helpers import create_random_email, create_random_password
from data import UsersTestData


class TestRegistration:
    # Регистрация аккаунта пользователя с валидными значениями Имени, Email и пароля
    def test_registration_new_account_success_submit(self, driver):
        random_email = create_random_email()
        random_password = create_random_password()
        driver.find_element(*TestLocators.button_login_in_main).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(TestLocators.button_register))
        driver.find_element(*TestLocators.button_register).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(TestLocators.button_submit))
        driver.find_element(*TestLocators.input_name).send_keys(UsersTestData.username)
        driver.find_element(*TestLocators.input_email).send_keys(random_email)
        driver.find_element(*TestLocators.input_password).send_keys(random_password)
        driver.find_element(*TestLocators.button_submit).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(TestLocators.button_login))
        assert driver.find_element(*TestLocators.button_register).is_displayed()
        
    # Регистрация аккаунта при вводе НЕвалидного по длине значения в поле "Пароль"
    @pytest.mark.parametrize('wrong_password', ['12345', 'S', ''])
    def test_registration_invalid_length_password_failed_submit(self, driver, wrong_password):
        random_email = create_random_email()
        driver.find_element(*TestLocators.button_login_in_main).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(TestLocators.button_register))
        driver.find_element(*TestLocators.button_register).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(TestLocators.button_submit))
        driver.find_element(*TestLocators.input_name).send_keys(UsersTestData.username)
        driver.find_element(*TestLocators.input_email).send_keys(random_email)
        driver.find_element(*TestLocators.input_password).send_keys(wrong_password)
        driver.find_element(*TestLocators.button_submit).click()
        assert driver.find_element(*TestLocators.button_submit).is_displayed()