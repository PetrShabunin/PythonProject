from page_object.base_page import BasePage
from selenium.webdriver.common.by import By


class ExamplePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    TITLE_TEXT = (By.XPATH, "//h1[text() = 'Example Domain']")


    def find_title_text(self):
        return self.wait_element(self.TITLE_TEXT)

