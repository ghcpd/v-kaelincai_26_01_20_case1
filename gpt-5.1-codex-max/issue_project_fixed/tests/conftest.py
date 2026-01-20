"""Pytest fixtures for PrettyTable formatting checks."""

import pytest
from prettytable import PrettyTable

CITY_DATA_HEADER = ["City name", "Area", "Population", "Annual Rainfall"]
CITY_DATA = [
    ["Adelaide", 1295, 1158259, 600.5],
    ["Brisbane", 5905, 1857594, 1146.4],
    ["Darwin", 112, 120900, 1714.7],
    ["Hobart", 1357, 205556, 619.5],
    ["Sydney", 2058, 4336374, 1214.8],
    ["Melbourne", 1566, 3806092, 646.9],
    ["Perth", 5386, 1554769, 869.4],
]


def build_city_table() -> PrettyTable:
    """Create a PrettyTable with the canonical city data."""
    table = PrettyTable()
    table.field_names = CITY_DATA_HEADER
    for row in CITY_DATA:
        table.add_row(row)
    return table


@pytest.fixture
def city_data() -> PrettyTable:
    """Provide a fresh PrettyTable for each test."""
    return build_city_table()


@pytest.fixture
def city_table_factory():
    """Expose a factory so tests can build multiple independent tables."""
    return build_city_table
