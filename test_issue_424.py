"""
Test file to reproduce PrettyTable Issue #424: Improve Tests

This test demonstrates the broken test_set_for_one_column test that uses
incorrect column names and doesn't properly verify that formatting changes
take effect.
"""

import pytest
from prettytable import PrettyTable


# Australian capital city data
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
    """Create the Australian capital city data table."""
    table = PrettyTable(CITY_DATA_HEADER)
    for row in CITY_DATA:
        table.add_row(row)
    return table


class TestBrokenColumnNames:
    """
    This test class demonstrates the issue #424.
    
    The broken test uses column names that don't exist in the actual data,
    but still passes because it only checks if slicing returns the same result
    (which it always does, regardless of whether formatting was applied).
    """

    def test_set_for_one_column_broken(self, city_data: PrettyTable) -> None:
        """
        THIS TEST IS BROKEN - It uses wrong column names!
        
        Issues:
        - Multiple column names don't exist in the data
        - Some attributes use wrong format types for the column data type
        
        The test passes because it only verifies that city_data.get_string()
        equals city_data[:].get_string(), which is always true regardless of
        whether the formatting was actually applied.
        """
        print("\n=== Testing BROKEN version (incorrect column names) ===")
        
        # These assignments silently fail because the columns don't exist!
        try:
            city_data.align["Rainfall"] = "l"  # WRONG: column name doesn't exist
            print("✗ Set align['Rainfall'] - column doesn't exist, silently added!")
        except KeyError:
            print("✓ KeyError raised for non-existent column")
        
        try:
            city_data.max_width["Name"] = 10  # WRONG: column name doesn't exist
            print("✗ Set max_width['Name'] - column doesn't exist, silently added!")
        except KeyError:
            print("✓ KeyError raised for non-existent column")
        
        try:
            city_data.int_format["Population"] = "4"  # This one is CORRECT
            print("✓ Set int_format['Population'] - correct column name")
        except KeyError:
            print("✗ Unexpected KeyError for 'Population'")
        
        try:
            # WRONG: Using float_format on an integer column
            city_data.float_format["Area"] = "2.2"
            print("✗ Set float_format['Area'] - wrong format type!")
        except KeyError:
            print("✓ KeyError raised for incorrect format type")
        
        # This assertion always passes but doesn't verify formatting was applied
        assert city_data.get_string() == city_data[:].get_string()
        print("\n⚠ Test passes but doesn't verify formatting actually works!")

    def test_set_for_one_column_fixed(self, city_data: PrettyTable) -> None:
        """
        FIXED version with correct column names and proper assertions.
        """
        print("\n=== Testing FIXED version (correct column names) ===")
        
        # Use correct column names
        city_data.min_width["City name"] = 15
        city_data.int_format["Area"] = "6"
        city_data.float_format["Annual Rainfall"] = "6.2"
        city_data.int_format["Population"] = "10"
        city_data.align["Annual Rainfall"] = "l"
        
        result = city_data.get_string()
        print("\nFormatted output:")
        print(result)
        
        # Verify the formatting was actually applied
        expected = """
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
+-----------------+--------+------------+-----------------+""".strip()
        
        assert result == expected
        print("\n✓ Formatting correctly applied!")


class TestColumnNameValidation:
    """Additional tests to demonstrate the silent failure behavior."""
    
    def test_nonexistent_column_behavior(self, city_data: PrettyTable) -> None:
        """Show what happens when you try to set attributes on non-existent columns."""
        print("\n=== Testing non-existent column behavior ===")
        print(f"Actual columns: {city_data.field_names}")
        
        # PrettyTable silently adds non-existent columns to the attribute dicts
        # This is the root cause of why the broken test passes!
        city_data.align["NonExistentColumn"] = "l"
        
        print(f"\nAlign dict after setting non-existent column: {city_data.align}")
        print("⚠ PrettyTable silently accepts non-existent column names!")
        print("   This is why the broken test passes without error.")


if __name__ == "__main__":
    # Run with: python test_issue_424.py
    pytest.main([__file__, "-v", "-s"])
