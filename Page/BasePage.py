from Setting.WebDriver import WebDriver
from selenium.webdriver.common.by import By
from Setting.AppLogger import AppLogger
from abc import ABC
from Browser.Frames import Frames


class BasePage(ABC):

    def __init__(self, locator, name):
        self.__locator = locator
        self.name = name

    def is_displayed(self):
        AppLogger.info(f"Is {self.name} displayed?")
        return WebDriver().instance.find_element(By.XPATH, self.__locator).is_displayed()

    def switch_to_frame(self):
        Frames.switch_to_frame(self.__locator)
