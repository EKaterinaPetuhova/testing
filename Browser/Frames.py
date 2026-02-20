from selenium.webdriver.common.by import By
from Setting.WebDriver import WebDriver
from Setting.AppLogger import AppLogger


class Frames:

    @staticmethod
    def switch_to_frame(locator):
        AppLogger.info("Switch to frame")
        frame = WebDriver().instance.find_element(By.XPATH, locator)
        return WebDriver().instance.switch_to.frame(frame)

    @staticmethod
    def switch_to_default_content():
        AppLogger.info("Switch to default content")
        return WebDriver().instance.switch_to.default_content()
