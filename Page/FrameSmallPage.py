from Page.BasePage import BasePage
from Element.Label import Label

class FrameSmallPage(BasePage):

    __main_text = Label("//*[@id='sampleHeading']", "Small Frame Text")

    def __init__(self):
        super().__init__("//*[@id='frame2']", "Small Frame Page")

    def get_main_text(self):
        self.switch_to_frame()
        return self.__main_text.get_text()