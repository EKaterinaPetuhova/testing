from selenium.common import NoAlertPresentException
from Setting.WebDriver import WebDriver
from Setting.AppLogger import AppLogger


class Alerts:

    @staticmethod
    def switch_to_alert():
        return WebDriver().instance.switch_to.alert

    @staticmethod
    def accept():
        AppLogger.info("Alert accept")
        return Alerts.switch_to_alert().accept()

    @staticmethod
    def is_displayed():
        try:
            Alerts.switch_to_alert()
            return True
        except NoAlertPresentException:
            return False

    @staticmethod
    def get_alert_text():
        AppLogger.info("Get alert text")
        return Alerts.switch_to_alert().text

    @staticmethod
    def send_keys(text):
        AppLogger.info(f"Send keys to alert: {text}")
        return Alerts.switch_to_alert().send_keys(text)
