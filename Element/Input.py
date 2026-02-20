from Element.BaseElement import BaseElement


class Input(BaseElement):

    def __init__(self, locator, name):
        super().__init__(locator, name)

    def type(self, text):
        self.find_element().send_keys(text)

    def clean_and_type(self, text):
        element = self.find_element()
        element.clear()
        element.send_keys(text)
