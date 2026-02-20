from Page.BasePage import BasePage
from Element.Input import Input
from Element.Slider import Slider


class SliderPage(BasePage):

    __slider_value_input = Input("//*[@id='sliderValue']", "Slider Value Input")
    __slider = Slider("//input[@type]", "Slider")

    def __init__(self):
        super().__init__("//*[@id='sliderContainer']", "Slider Page")

    def set_value_slider(self, value):
        self.__slider.set_value(value)

    def get_value_input(self):
        return self.__slider_value_input.get_value()
