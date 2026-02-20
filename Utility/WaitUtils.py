import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Setting.WebDriver import WebDriver
from Setting.ConfigManager import ConfigManager


class Wait:

    __timeout = ConfigManager.get_config_model().timeout

    @staticmethod
    def wait_located(locator):
        return WebDriverWait(WebDriver().instance, Wait.__timeout).until(
            EC.presence_of_element_located((By.XPATH, locator)))

    @staticmethod
    def wait_click(locator):
        return WebDriverWait(WebDriver().instance, Wait.__timeout).until(
            EC.element_to_be_clickable((By.XPATH, locator)))

    @staticmethod
    def wait_download(file_path):
        return WebDriverWait(WebDriver().instance, Wait.__timeout).until(
            lambda driver: os.path.exists(file_path) and os.path.getsize(file_path) > 0)
