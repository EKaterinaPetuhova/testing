from Utility.DidgitUtils import DigitUtils
from Page.HomePage import HomePage
from Setting.AppLogger import AppLogger
from Page.LeftPanelPage import LeftPanelPage
from Page.SliderPage import SliderPage
from Page.ProgressBarPage import ProgressBarPage
from Utility.JavaScripts import JavaScripts
from Data.Menu import Menu

class TestCase5:

    def test_case(self, setup, get_data):
        AppLogger.info("Start test_case5.py")

        home_page = HomePage()
        assert home_page.is_displayed()

        home_page.click_card(Menu.WIDGETS)
        left_panel_page = LeftPanelPage()

        JavaScripts.scroll_down()
        left_panel_page.click_group_element(Menu.WIDGETS, Menu.SLIDER)
        slider_page = SliderPage()
        assert slider_page.is_displayed()

        value = DigitUtils.generate_digit()
        slider_page.set_value_slider(value)
        assert value == int(slider_page.get_value_input())

        JavaScripts.scroll_down()
        left_panel_page.click_group_element(Menu.WIDGETS, Menu.PROGRESS_BAR)
        JavaScripts.scroll_up()
        progress_bar_page = ProgressBarPage()
        assert progress_bar_page.is_displayed()

        progress_bar_page.click_start_stop()
        progress_bar_page.wait_progress(get_data.age)
        progress_bar_page.click_start_stop()
        age = progress_bar_page.get_value_progress_bar()
        AppLogger.info("Сomparison of age and progress bar")
        assert abs(age - int(get_data.age)) <= 2
