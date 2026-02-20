from Page.BasePage import BasePage
from Element.Label import Label

class FrameChildPage(BasePage):

    __main_text = Label("//body", "Child Frame Text")

    def __init__(self):
        super().__init__("//iframe[@srcdoc]", "Child Frame Page")

    def get_main_text(self):
        self.switch_to_frame()
        return self.__main_text.get_text()