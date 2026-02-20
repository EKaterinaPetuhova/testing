from py_selenium_auto.forms.form import Form
from py_selenium_auto_core.locator.locator import Locator
from py_selenium_auto.elements.text_box import TextBox


class FileForm(Form):
    __text = TextBox(Locator.by_xpath("//*[@class='__page-1']"), "Random Text")

    def __init__(self):
        super().__init__(Locator.by_xpath("//*[contains(@class,'js-doc-page')]"), "File Form")

    def get_text_form(self):
        self.__text.state.wait_for_displayed()
        return self.__text.text
