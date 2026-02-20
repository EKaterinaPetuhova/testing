import os
from Utility.WaitUtils import Wait
from Page.HomePage import HomePage
from Setting.AppLogger import AppLogger
from Page.LeftPanelPage import LeftPanelPage
from Page.UploadDownloadPage import UploadDownloadPage
from Utility.JavaScripts import JavaScripts
from Data.Menu import Menu


class TestCase7:

    def test_case(self, setup, get_data):
        AppLogger.info("Start test_case7.py")

        home_page = HomePage()
        assert home_page.is_displayed()

        home_page.click_card(Menu.ELEMENTS)
        left_panel_page = LeftPanelPage()

        JavaScripts.scroll_down()
        left_panel_page.click_group_element(Menu.ELEMENTS, Menu.UPLOAD_DOWNLOAD)
        upload_download_page = UploadDownloadPage()
        assert upload_download_page.is_displayed()

        AppLogger.info("Download file")
        upload_download_page.click_download()
        dir = os.path.expanduser("~/Downloads")
        Wait.wait_download(os.path.join(dir, upload_download_page.get_name_file()))
        assert os.path.exists(os.path.join(dir, upload_download_page.get_name_file()))

        AppLogger.info("Uploading file")
        upload_download_page.choose_file(os.path.join(dir, get_data.file))
        AppLogger.info("Check file name in file path")
        assert get_data.file in upload_download_page.get_file_path()
