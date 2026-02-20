from Page.BasePage import BasePage
from Element.Label import Label
from Page.FrameChildPage import FrameChildPage

class FrameParentPage(BasePage):

    __main_text = Label("//body", "Parent Frame Text")
    child_frame = FrameChildPage()

    def __init__(self):
        super().__init__("//*[@id='frame1']", "Parent Frame Page")

    def get_main_text(self):
        self.switch_to_frame()
        return self.__main_text.get_text()

    def get_child_frame_text(self):
        self.switch_to_frame()
        return self.child_frame.get_main_text()
