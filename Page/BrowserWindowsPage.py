from Page.BasePage import BasePage
from Element.Button import Button


class BrowserWindowsPage(BasePage):

    __new_tab_button = Button("//*[@id='tabButton']", "New Tab")

    def __init__(self):
        super().__init__("//*[@id='browserWindows']", "Browser Windows Page")

    def click_new_tab(self):
        self.__new_tab_button.click()
