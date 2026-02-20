from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from Setting.ConfigManager import ConfigManager


class WebDriver:

    __instance = None
    __driver = None
    __model = None

    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super(WebDriver, cls).__new__(cls)
            cls.__model = ConfigManager.get_config_model()
            cls.__initialize_driver()
        return cls.__instance

    @classmethod
    def __initialize_driver(cls):

        if cls.__driver is None:

            if cls.__model.browser == "chrome":
                list_option = ChromeOptions()
                list_option.page_load_strategy = cls.__model.load_strategy
                for i in cls.__model.options:
                    list_option.add_argument(i)
                service = ChromeService(ChromeDriverManager().install())
                cls.__driver = webdriver.Chrome(service=service, options=list_option)

            elif cls.__model.browser == "firefox":
                list_option = FirefoxOptions()
                list_option.page_load_strategy = cls.__model.load_strategy
                for i in cls.__model.options:
                    list_option.add_argument(i)
                service = FirefoxService(GeckoDriverManager().install())
                cls.__driver = webdriver.Firefox(service=service, options=list_option)

    @property
    def instance(self):
        return self.__driver

    @classmethod
    def open(cls):
        cls.__driver.get(cls.__model.url)

    @classmethod
    def quit(cls):
        if cls.__driver:
            cls.__driver.quit()
            cls.__driver = None
            cls.__instance = None
