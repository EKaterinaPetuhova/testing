from Page.AlertsPage import AlertsPage
from Page.HomePage import HomePage
from Setting.AppLogger import AppLogger
from Browser.Alerts import Alerts
from Utility.StringUtils import StringUtils
from Page.LeftPanelPage import LeftPanelPage
from Data.Menu import Menu


class TestCase1:

    def test_case(self, setup, get_data):
        AppLogger.info("Start test_case1.py")

        home_page = HomePage()
        assert home_page.is_displayed()

        home_page.click_card(Menu.ALERTS_FRAMES)
        left_panel_page = LeftPanelPage()

        left_panel_page.click_group_element(Menu.ALERTS_FRAMES, Menu.ALERTS)
        alerts_page = AlertsPage()
        assert alerts_page.is_displayed()

        alerts_page.click_view_alerts()
        assert Alerts.get_alert_text() == get_data.alert_text
        Alerts.accept()
        assert not Alerts.is_displayed()

        alerts_page.click_confirm()
        assert Alerts.get_alert_text() == get_data.confirm_text
        Alerts.accept()
        assert not Alerts.is_displayed()
        assert alerts_page.text_confirm_is_disp()

        alerts_page.click_prompt()
        assert Alerts.get_alert_text() == get_data.prompt
        Alerts.send_keys(StringUtils.generate_text())
        Alerts.accept()
        assert not Alerts.is_displayed()
        assert alerts_page.text_prompt_is_disp()
