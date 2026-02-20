from Page.BasePage import BasePage
from Element.Button import Button
from Element.Label import Label


class AlertsPage(BasePage):

    __view_alerts_button = Button("//*[@id='alertButton']", "Button To See Alert")
    __confirm_button = Button("//*[@id='confirmButton']", "Confirm Button")
    __text_confirm = Label("//*[@id='confirmResult']","Confirm Alert Text")
    __text_prompt = Label("//*[@id='promptResult']","Prompt Alert Text")
    __prompt_button = Button("//*[@id='promtButton']", "Prompt Button")

    def __init__(self):
        super().__init__("//*[@id='javascriptAlertsWrapper']", "Alerts Page")

    def click_view_alerts(self):
        self.__view_alerts_button.click()

    def click_confirm(self):
        self.__confirm_button.click()

    def text_confirm_is_disp(self):
        return self.__text_confirm.find_element().is_displayed()

    def click_prompt(self):
        self.__prompt_button.click()

    def text_prompt_is_disp(self):
        return self.__text_prompt.find_element().is_displayed()
