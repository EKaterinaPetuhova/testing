from Page.BasePage import BasePage
from Element.Button import Button


class LinksPage(BasePage):

    __home_button = Button("//*[@id='simpleLink']", "Home")

    def __init__(self):
        super().__init__("//*[@id='linkWrapper']", "Links Page")

    def click_home(self):
        self.__home_button.click()
