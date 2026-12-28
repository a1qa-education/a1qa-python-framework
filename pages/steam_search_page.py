from decimal import Decimal

from framework.ui.elements.button import Button
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage
from models.steam_models import Game


class SteamSearchPage(BasePage):
    def __init__(self, page):
        self.results = Label(
            page,
            "#search_resultsRows a.search_result_row",
            "Search results",
        )

        self.sort_menu = Button(
            page,
            "#sort_by_trigger",
            "Sort menu",
        )

        self.players_heading = Button(
            page,
            page.get_by_text(
                "Narrow by number of players",
                exact=True,
            ),
            "Players section",
        )

        unique_element = Label(
            page,
            "#search_resultsRows",
            "Results container",
        )

        super().__init__(page, unique_element, "Steam Search")

    def os_filter(self, value: str) -> Button:
        return Button(
            self.page,
            f'[data-param="os"][data-value="{value}"]',
            f"OS filter: {value}",
        )

    def player_filter(self, value: str) -> Button:
        return Button(
            self.page,
            f'[data-param="category3"][data-value="{value}"]',
            f"Player filter: {value}",
        )

    def set_os(self, value: str) -> None:
        self.os_filter(value).click()

    def set_players(self, value: str) -> None:
        player = self.player_filter(value)

        if not player.locator.is_visible():
            self.players_heading.click()

        player.click()

    def sort_by(self, label: str) -> None:
        self.sort_menu.click()

        option = Button(
            self.page,
            self.page.locator("#sort_by_Dropdown").get_by_text(
                label,
                exact=True,
            ),
            f"Sort option: {label}",
        )

        option.click()

    def _read_game(self, row) -> Game:
        name = Label(
            self.page,
            row.locator(".title"),
            "Game title",
        ).get_text().strip()

        raw_price = Label(
            self.page,
            row.locator(".discount_final_price"),
            "Final price",
        ).get_text()

        price = Decimal(
            raw_price.replace("$", "").replace(",", "").strip()
        )

        return Game(name, price)

    def get_games(self, limit: int) -> list[Game]:
        return [
            self._read_game(self.results.locator.nth(index))
            for index in range(limit)
        ]