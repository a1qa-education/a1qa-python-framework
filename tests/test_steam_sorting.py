import re

import pytest
from playwright.sync_api import expect

from configs.settings import TEST_APP_URL
from models.steam_models import load_cases
from pages.steam_home_page import SteamHomePage
from pages.steam_search_page import SteamSearchPage


CASES = load_cases()


@pytest.mark.parametrize(
    "case",
    CASES,
    ids=[case.case_id for case in CASES],
)
def test_steam_price_sorting(browser, case):
    home = SteamHomePage(browser.page)
    home.open(TEST_APP_URL)

    expect(home.search.locator).to_be_visible()
    home.search_for(case.query)

    results = SteamSearchPage(browser.page)
    expect(results.results.locator.nth(case.limit - 1)).to_be_visible()

    results.set_os(case.os_value)
    expect(results.os_filter(case.os_value).locator).to_have_class(
        re.compile(r"\bchecked\b")
    )

    results.set_players(case.player_value)
    expect(results.player_filter(case.player_value).locator).to_have_class(
        re.compile(r"\bchecked\b")
    )

    results.sort_by(case.sort_name)
    expect(results.sort_menu.locator).to_have_text(case.sort_name)
    expect(results.results.locator.nth(case.limit - 1)).to_be_visible()

    games = results.get_games(case.limit)

    assert len(games) == case.limit
    assert all(game.name for game in games)

    prices = [game.price for game in games]

    expected_prices = [
        game.price
        for game in sorted(
            games,
            key=lambda game: game.price,
            reverse=case.descending,
        )
    ]

    assert prices == expected_prices