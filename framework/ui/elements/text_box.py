from typing import Union

from playwright.sync_api import Locator, Page

from framework.ui.constants.elements import ElementType
from framework.ui.elements.base_element import BaseElement


class TextBox(BaseElement):

    def __init__(self, page: Page, locator: Union[Locator, str], name: str):
        super().__init__(page, locator, name, ElementType.TEXT_BOX)
    def fill(self, text: str) -> None:
        self.locator.fill(text)

    def press(self, key: str) -> None:
        self.locator.press(key)
