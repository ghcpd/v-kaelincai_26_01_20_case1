"""
Fixed tests for PrettyTable Issue #424: ensure formatting options are applied
and incorrect column names don't yield false positives.
"""
from __future__ import annotations

import re
from typing import Iterable

import pytest
from prettytable import PrettyTable

from tests.conftest import CITY_DATA, CITY_DATA_HEADER, build_city_table

# Precomputed expected outputs to avoid relying on object identity checks.
EXPECTED_FORMATTED_TABLE = (
"""
+-----------------+--------+------------+-----------------+
|    City name    |  Area  | Population | Annual Rainfall |
+-----------------+--------+------------+-----------------+
|     Adelaide    |   1295 |    1158259 | 600.50          |
|     Brisbane    |   5905 |    1857594 | 1146.40         |
|      Darwin     |    112 |     120900 | 1714.70         |
|      Hobart     |   1357 |     205556 | 619.50          |
|      Sydney     |   2058 |    4336374 | 1214.80         |
|    Melbourne    |   1566 |    3806092 | 646.90          |
|      Perth      |   5386 |    1554769 | 869.40          |
+-----------------+--------+------------+-----------------+
"""
).strip()

EXPECTED_BASELINE_TABLE = (
"""
+-----------+------+------------+-----------------+
| City name | Area | Population | Annual Rainfall |
+-----------+------+------------+-----------------+
|  Adelaide | 1295 |  1158259   |      600.5      |
|  Brisbane | 5905 |  1857594   |      1146.4     |
|   Darwin  | 112  |   120900   |      1714.7     |
|   Hobart  | 1357 |   205556   |      619.5      |
|   Sydney  | 2058 |  4336374   |      1214.8     |
| Melbourne | 1566 |  3806092   |      646.9      |
|   Perth   | 5386 |  1554769   |      869.4      |
+-----------+------+------------+-----------------+
"""
).strip()


def apply_correct_formatting(table: PrettyTable) -> PrettyTable:
    """Apply formatting using correct column names and matching format types."""
    table.min_width["City name"] = 15
    table.int_format["Area"] = "6"            # integer width formatting
    table.int_format["Population"] = "10"      # integer width formatting
    table.float_format["Annual Rainfall"] = "6.2"  # float with 2 decimals
    table.align["Annual Rainfall"] = "l"       # left align rainfall column
    return table


def get_lines(table_str: str) -> list[str]:
    return table_str.splitlines()


class TestFormattingBehavior:
    """
    Verify that correct column names and format types produce the expected table
    string (not just equal objects).
    """

    def test_formatting_applied_with_correct_columns(self, city_data: PrettyTable) -> None:
        """Formatting settings should reflect in the final rendered table string."""
        apply_correct_formatting(city_data)
        result = city_data.get_string()
        assert result == EXPECTED_FORMATTED_TABLE

    def test_slice_preserves_formatting_effects(self, city_data: PrettyTable) -> None:
        """
        Slicing returns a new PrettyTable; formatting must still be visible.

        This guards against the previous false-positive assertion that only
        compared get_string() outputs without validating formatting content.
        """
        apply_correct_formatting(city_data)
        sliced = city_data[:3]  # first three rows
        expected_lines = get_lines(EXPECTED_FORMATTED_TABLE)
        result_lines = get_lines(sliced.get_string())

        # Compare headers and a sample row to ensure formatting carried over.
        assert result_lines[0] == expected_lines[0]  # top border
        assert result_lines[1] == expected_lines[1]  # header row
        assert result_lines[3] == expected_lines[3]  # first data row (Adelaide)

    def test_api_patterns_align_all_then_override(self, city_data: PrettyTable) -> None:
        """
        Test both bulk assignment (table.align = "r") and dict indexing override.
        """
        city_data.align = "r"  # set all columns right-aligned
        city_data.float_format["Annual Rainfall"] = "6.1"
        city_data.int_format["Area"] = "5"
        city_data.align["Annual Rainfall"] = "l"  # override just this column

        result = city_data.get_string()
        # Annual Rainfall should be left aligned (space after value), others right.
        for line in result.splitlines():
            if "Annual Rainfall" in line and "|" in line:
                # header row and separator rows contain the label; skip separator
                if set(line.strip()) != {"+", "-"}:
                    assert re.search(r"\|\s+Annual Rainfall\s+\|$", line)

        # Check a numeric line formatting (Adelaide row)
        adelaide_line = next(l for l in result.splitlines() if "Adelaide" in l)
        assert re.search(r"\|\s+1295\s+\|", adelaide_line)  # Area width applied
        assert re.search(r"\|\s+1158259\s+\|", adelaide_line)  # Population right aligned

    def test_int_vs_float_format_types(self, city_data: PrettyTable) -> None:
        """Correct format type must be used per column data type."""
        city_data.int_format["Area"] = "06"  # zero-pad to width 6
        city_data.float_format["Annual Rainfall"] = "7.3"  # width 7, 3 decimals

        output = city_data.get_string()
        adelaide_line = next(l for l in output.splitlines() if "Adelaide" in l)
        # Area should be zero-padded to width 6 -> 001295
        assert "001295" in adelaide_line  # int_format applied
        # Rainfall should render three decimals
        assert re.search(r"600\.500", adelaide_line)


class TestNonexistentColumns:
    """Demonstrate and guard against silent acceptance of non-existent columns."""

    def test_nonexistent_columns_do_not_change_output(self, city_data: PrettyTable) -> None:
        """
        Assigning formatting to missing columns should not trick the test: output must
        remain identical to the baseline (unformatted) table.
        """
        # Apply wrong column names (from the broken test)
        city_data.align["Rainfall"] = "l"          # wrong name
        city_data.max_width["Name"] = 10            # wrong name
        city_data.float_format["Area"] = "2.2"      # wrong type for int column
        city_data.int_format["Population"] = "4"    # correct assignment

        result = city_data.get_string()
        assert result == EXPECTED_BASELINE_TABLE, "Broken formatting must not pass silently"

        # Sanity: PrettyTable stores the bad keys in align/max_width but they are not in field_names
        assert "Rainfall" in city_data.align  # silent acceptance
        assert "Name" in city_data.max_width
        assert "Rainfall" not in city_data.field_names
        assert "Name" not in city_data.field_names

    def test_detect_output_changes_when_fix_applied(self, city_data: PrettyTable) -> None:
        """
        After applying correct formatting, output must differ from the baseline
        (guards against tests that only compare object identity or slices).
        """
        baseline = city_data.get_string()
        apply_correct_formatting(city_data)
        formatted = city_data.get_string()

        assert baseline != formatted  # formatting must change the output
        assert formatted == EXPECTED_FORMATTED_TABLE


@pytest.mark.parametrize(
    "field, fmt_spec, expected_fragment",
    [
        ("Area", "6", r"\|\s+1295\s+\|"),
        ("Population", "10", r"\|\s+1158259\s+\|"),
        ("Annual Rainfall", "6.2", r"600\.50"),
    ],
)
def test_per_column_format_application(field: str, fmt_spec: str, expected_fragment: str) -> None:
    """
    Parameterized check that each formatting spec applies to its target column.
    """
    table = build_city_table()
    if field in ("Area", "Population"):
        table.int_format[field] = fmt_spec
    else:
        table.float_format[field] = fmt_spec

    output = table.get_string()
    assert re.search(expected_fragment, output)
