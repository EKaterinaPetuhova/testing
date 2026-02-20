from Page.NestedFramesPage import NestedFramesPage
from Page.HomePage import HomePage
from Setting.AppLogger import AppLogger
from Page.FramesPage import FramesPage
from Page.LeftPanelPage import LeftPanelPage
from Utility.JavaScripts import JavaScripts
from Data.Menu import Menu


class TestCase2:

    def test_case(self, setup, get_data):
        AppLogger.info("Start test_case2.py")

        home_page = HomePage()
        assert home_page.is_displayed()

        home_page.click_card(Menu.ALERTS)
        left_panel_page = LeftPanelPage()

        JavaScripts.scroll_down()
        left_panel_page.click_group_element(Menu.ALERTS, Menu.NESTED_FRAMES)
        nested_frames_page = NestedFramesPage()
        assert nested_frames_page.is_displayed()

        AppLogger.info("Comparison text from frames")
        assert nested_frames_page.get_parent_frame_text() == get_data.text_parent_frame
        assert nested_frames_page.get_child_frame_text() == get_data.text_child_frame

        left_panel_page.click_group_element(Menu.ALERTS, Menu.FRAMES)
        frames_page = FramesPage()
        assert frames_page.is_displayed()
        AppLogger.info("Comparison text from frames")
        assert frames_page.get_text_big_frame() == frames_page.get_text_small_frame()
