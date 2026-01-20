"""
Pytest configuration and shared fixtures for PrettyTable Issue #424 tests.

This module contains the test data and fixtures used across all test modules.
"""

import pytest
from prettytable import PrettyTable


# Australian capital city data - these are the CORRECT column names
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


@pytest.fixture(scope="function")
def city_data() -> PrettyTable:
    """
    Create a fresh PrettyTable with Australian capital city data.
    
    Returns:
        PrettyTable: A table with columns:
            - City name (str): Name of the city
            - Area (int): Area in square kilometers
            - Population (int): Population count
            - Annual Rainfall (float): Rainfall in millimeters
    """
    table = PrettyTable(CITY_DATA_HEADER)
    for row in CITY_DATA:
        table.add_row(row)
    return table


@pytest.fixture(scope="function")
def empty_table() -> PrettyTable:
    """
    Create an empty PrettyTable with the standard headers.
    
    Returns:
        PrettyTable: An empty table with the city data headers.
    """
    return PrettyTable(CITY_DATA_HEADER)
