from Element.BaseElement import BaseElement


class Label(BaseElement):

    def __init__(self, locator, name):
        super().__init__(locator, name)

    def get_text(self):
        return self.find_element().text
