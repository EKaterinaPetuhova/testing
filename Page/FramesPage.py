from Page.BasePage import BasePage
from Browser.Frames import Frames
from Page.FrameBigPage import FrameBigPage
from Page.FrameSmallPage import FrameSmallPage


class FramesPage(BasePage):

    big_frame = FrameBigPage()
    small_frame = FrameSmallPage()

    def __init__(self):
        super().__init__("//*[@id='frame2Wrapper']", "Frames Page")

    def __get_frame_text(self, frame):
        text = frame.get_main_text()
        Frames.switch_to_default_content()
        return text

    def get_text_big_frame(self):
        return self.__get_frame_text(self.big_frame)

    def get_text_small_frame(self):
        return self.__get_frame_text(self.small_frame)
