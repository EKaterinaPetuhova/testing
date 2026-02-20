from Page.HomePage import HomePage
from Setting.AppLogger import AppLogger
from Page.LeftPanelPage import LeftPanelPage
from Page.WebTablesPage import WebTablesPage
import pytest
from Data.DataManager import DataManager
from Data.Menu import Menu

class TestCase3:

    @pytest.mark.parametrize("user_data", DataManager.get_data_model().users)
    def test_case(self, setup, user_data):

        AppLogger.info("Start test_case3.py")

        home_page = HomePage()
        assert home_page.is_displayed()

        home_page.click_card(Menu.ELEMENTS)
        left_panel_page = LeftPanelPage()

        left_panel_page.click_group_element(Menu.ELEMENTS, Menu.WEB_TABLES)
        web_tables_page = WebTablesPage()
        assert web_tables_page.is_displayed()

        web_tables_page.click_add()

        assert web_tables_page.user_form.is_displayed()
        web_tables_page.filling_form(data=user_data)
        assert web_tables_page.is_displayed()
        AppLogger.info("Check user in table")
        assert user_data.model_dump() in [i.model_dump() for i in web_tables_page.get_data_table()]

        count = len(web_tables_page.get_data_table())
        web_tables_page.click_delete(user_data.model_dump())
        AppLogger.info("Check count record")
        assert count > len(web_tables_page.get_data_table())
        assert user_data.model_dump() not in [i.model_dump() for i in web_tables_page.get_data_table()]
