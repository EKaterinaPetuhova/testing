from datetime import datetime
from Page.HomePage import HomePage
from Setting.AppLogger import AppLogger
from Page.LeftPanelPage import LeftPanelPage
from Page.DatePickerPage import DatePickerPage
from Utility.DateUtils import DateUtils
from Utility.JavaScripts import JavaScripts
from Data.Menu import Menu


class TestCase6:

    def test_case(self, setup, get_data):
        AppLogger.info("Start test_case6.py")

        home_page = HomePage()
        assert home_page.is_displayed()

        home_page.click_card(Menu.WIDGETS)
        left_panel_page = LeftPanelPage()

        JavaScripts.scroll_down()
        left_panel_page.click_group_element(Menu.WIDGETS, Menu.DATE_PICKER)
        date_picker_page = DatePickerPage()
        assert date_picker_page.is_displayed()

        AppLogger.info("Comparison with the current date and time")
        date = datetime.now()
        assert date_picker_page.get_date() == DateUtils.format_date(date, 2, "/")
        assert DateUtils.format_date_time(date) == date_picker_page.get_time_and_date()

        AppLogger.info("Date selection")
        date = DateUtils.get_nearest_date(get_data.date)
        date_picker_page.set_date(f"{date.strftime("%B")} {date.day}", date.strftime("%B"), date.year)
        assert date_picker_page.get_date() == DateUtils.format_date(date, 2, "/")
