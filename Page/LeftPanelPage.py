from Page.BasePage import BasePage
from Element.Button import Button
from Data.Menu import Menu


class LeftPanelPage(BasePage):

    __links_button = Button("//*[@class='element-group' and contains(.,'Elements')]//*[@id='item-5']",
                            "Elements.btn[5]")

    def __init__(self):
        super().__init__("//*[@class='left-pannel']", "Left Panel Page")

    def click_card(self, card: Menu):
        button = Button(f"//*[@class='element-group' and contains(.,'{card.value}')]",
                        f"{card.value} Button")
        button.click()

    def click_group_element(self, card: Menu, element: Menu):
        locator = f"//*[@class='element-group' and contains(.,'{card.value}')]//*[@id and contains(.,'{element.value}')]"
        button = Button(locator, f"{card.value}.btn[{element.value}]")
        button.click()

    def click_links(self):
        self.__links_button.click()
