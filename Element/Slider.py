from selenium.webdriver import Keys, ActionChains
from Element.BaseElement import BaseElement
from Setting.WebDriver import WebDriver


class Slider(BaseElement):

    __max = "max"
    __min = "min"
    __width = "width"

    def __init__(self, locator, name):
        super().__init__(locator, name)

    def __get_pixel_size(self):
        return self.find_element().size[self.__width] / (
                int(self.get_attribute(self.__max)) - int(self.get_attribute(self.__min)))

    def __get_offset(self, value):
        px_size = self.__get_pixel_size()
        return (value - int(self.get_value())) * px_size - int(self.get_value()) * px_size

    def __fix_error(self, delta):
        if delta > 0:
            arrow = Keys.ARROW_RIGHT
        else:
            arrow = Keys.ARROW_LEFT
        for i in range(abs(delta)):
            self.find_element().send_keys(arrow)

    def set_value(self, value):
        actions = ActionChains(WebDriver().instance)
        actions.click_and_hold(self.find_element()).move_by_offset(self.__get_offset(value), 0).release().perform()
        if abs(value - int(self.get_value())) != 0:
            self.__fix_error(value - int(self.get_value()))
