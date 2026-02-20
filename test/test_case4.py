from Page.HomePage import HomePage
from Setting.AppLogger import AppLogger
from Page.LeftPanelPage import LeftPanelPage
from Page.BrowserWindowsPage import BrowserWindowsPage
from Page.SamplePage import SamplePage
from Page.LinksPage import LinksPage
from Browser.Handles import Handles
from Data.Menu import Menu


class TestCase4:

    def test_case(self, setup, get_data):

        AppLogger.info("Start test_case4.py")

        home_page = HomePage()
        assert home_page.is_displayed()

        home_page.click_card(Menu.ALERTS)
        left_panel_page = LeftPanelPage()

        left_panel_page.click_group_element(Menu.ALERTS, Menu.BROWSER_WINDOWS)
        browser_page = BrowserWindowsPage()
        assert browser_page.is_displayed()

        browser_page.click_new_tab()
        main_handles = Handles.get_current_handel()
        Handles.switch_to_handel(Handles.get_last_handel())
        sample_page = SamplePage()
        assert get_data.tab in Handles.get_url()
        assert sample_page.is_displayed()

        Handles.close()
        Handles.switch_to_handel(main_handles)
        assert browser_page.is_displayed()

        left_panel_page.click_card(Menu.ELEMENTS)
        left_panel_page.click_links()
        links_page = LinksPage()
        assert links_page.is_displayed()

        count_handles = len(Handles.get_all_handles())
        links_page.click_home()
        assert count_handles < len(Handles.get_all_handles())
        main_handles = Handles.get_current_handel()
        Handles.switch_to_handel(Handles.get_last_handel())
        assert home_page.is_displayed()
        Handles.switch_to_handel(main_handles)
        assert links_page.is_displayed()
