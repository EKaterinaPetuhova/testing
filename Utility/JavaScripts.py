from Setting.WebDriver import WebDriver
from Setting.AppLogger import AppLogger


class JavaScripts:

    @staticmethod
    def scroll_down():
        AppLogger.info(f"Scrolling down")
        return WebDriver().instance.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    @staticmethod
    def scroll_up():
        AppLogger.info(f"Scrolling up")
        WebDriver().instance.execute_script("window.scrollTo(0, 0);")
