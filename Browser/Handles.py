from Setting.WebDriver import WebDriver
from Setting.AppLogger import AppLogger


class Handles:

    @staticmethod
    def get_all_handles():
        AppLogger.info("Get list open handles")
        return WebDriver().instance.window_handles

    @staticmethod
    def switch_to_handel(handle):
        AppLogger.info("Switch handel")
        return WebDriver().instance.switch_to.window(handle)

    @staticmethod
    def get_current_handel():
        AppLogger.info("Get current handel")
        return WebDriver().instance.current_window_handle

    @staticmethod
    def get_url():
        AppLogger.info("Get url")
        return WebDriver().instance.current_url

    @staticmethod
    def get_last_handel():
        AppLogger.info("Get last handel")
        return Handles.get_all_handles()[-1]

    @staticmethod
    def close():
        AppLogger.info("Close handel")
        return WebDriver().instance.close()
