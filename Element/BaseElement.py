from Setting.AppLogger import AppLogger
from abc import ABC
from Utility.WaitUtils import Wait


class BaseElement(ABC):
    __value = "value"

    def __init__(self, locator, name):
        self.__locator = locator
        self.name = name

    def find_element(self):
        return Wait.wait_located(self.__locator)

    def click(self):
        AppLogger.info(f"Clicking {self.name}")
        return Wait.wait_click(self.__locator).click()

    def get_value(self):
        return self.find_element().get_attribute(self.__value)

    def get_attribute(self, name_attribute):
        return self.find_element().get_attribute(name_attribute)
