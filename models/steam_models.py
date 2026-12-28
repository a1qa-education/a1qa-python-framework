import json
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path


@dataclass(frozen=True)
class SteamCase:
    case_id: str
    query: str
    os_value: str
    player_value: str
    sort_name: str
    descending: bool
    limit: int = 10


@dataclass(frozen=True)
class Game:
    name: str
    price: Decimal


def load_cases() -> list[SteamCase]:
    data_path = (
        Path(__file__).resolve().parents[1]
        / "data"
        / "steam_cases.json"
    )

    with data_path.open(encoding="utf-8") as file:
        raw_cases = json.load(file)

    return [SteamCase(**item) for item in raw_cases]