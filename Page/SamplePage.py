from Page.BasePage import BasePage


class SamplePage(BasePage):

    def __init__(self):
        super().__init__("//*[@id='sampleHeading']", "Sample Page")
