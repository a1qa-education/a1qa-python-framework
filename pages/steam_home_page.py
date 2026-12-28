from framework.ui.elements.text_box import TextBox
from framework.ui.pages.base_page import BasePage


class SteamHomePage(BasePage):
    def __init__(self, page):
        self.search = TextBox(page,page.locator("#store_nav_search_term"),"Store search")

        super().__init__(page, self.search, "Steam Home")

    def open(self, base_url: str) -> None:
        self.page.goto(f"{base_url}?l=english&cc=us")

    def search_for(self, query: str) -> None:
        self.search.fill(query)
        self.search.press("Enter")