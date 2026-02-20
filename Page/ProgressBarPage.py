from Page.BasePage import BasePage
from Element.Button import Button
from Element.ProgressBar import ProgressBar


class ProgressBarPage(BasePage):

    __start_stop_button = Button("//*[@id='startStopButton']", "Start/Stop")
    __progress_bar = ProgressBar("//*[@role='progressbar']","Progress Bar")

    __aria_valuenow = "aria-valuenow"

    def __init__(self):
        super().__init__("//*[@id='progressBarContainer']", "Progress Bar Page")

    def click_start_stop(self):
        self.__start_stop_button.click()

    def wait_progress(self, value):
        while self.__progress_bar.get_attribute(self.__aria_valuenow) != str(value):
            pass

    def get_value_progress_bar(self):
        return int(self.__progress_bar.get_attribute(self.__aria_valuenow))
