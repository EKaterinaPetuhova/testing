from Page.BasePage import BasePage
from Element.Button import Button
from Data.Menu import Menu


class HomePage(BasePage):

    def __init__(self):
        super().__init__("//*[@class='home-banner']", "Home Page")

    def click_card(self, card: Menu):
        button = Button(f"//*[contains(@class,'top-card') and contains(.,'{card.value}')]",
                        f"{card.value} Button")
        button.click()
