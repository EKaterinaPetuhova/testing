from Page.BasePage import BasePage
from Browser.Frames import Frames
from Page.FrameParentPage import FrameParentPage


class NestedFramesPage(BasePage):

    parent_frame = FrameParentPage()

    def __init__(self):
        super().__init__("//*[@id='framesWrapper']", "Nested Frames Page")

    def get_parent_frame_text(self):
        text = self.parent_frame.get_main_text()
        Frames.switch_to_default_content()
        return text

    def get_child_frame_text(self):
        text = self.parent_frame.get_child_frame_text()
        Frames.switch_to_default_content()
        return text
