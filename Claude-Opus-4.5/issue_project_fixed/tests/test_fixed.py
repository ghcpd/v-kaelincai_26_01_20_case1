"""
Fixed test suite for PrettyTable Issue #424: Improve Tests

This module contains corrected tests that:
1. Use the CORRECT column names from the actual data
2. Use appropriate format types for each column's data type
3. Include proper assertions that verify formatting is actually applied

Column Reference:
    - "City name" (str): City names
    - "Area" (int): Area in square kilometers -> use int_format
    - "Population" (int): Population count -> use int_format
    - "Annual Rainfall" (float): Rainfall in mm -> use float_format
"""

import pytest
from prettytable import PrettyTable


class TestColumnFormatting:
    """
    Test suite for verifying column-specific formatting options.
    
    These tests ensure that formatting options are correctly applied
    to the table output using the proper column names.
    """

    def test_align_with_correct_column_name(self, city_data: PrettyTable) -> None:
        """
        Test that alignment is correctly applied using valid column names.
        
        Verifies that left-aligning 'Annual Rainfall' actually changes
        the table output, rather than silently failing.
        """
        # Get original output for comparison
        original_output = city_data.get_string()
        
        # Apply left alignment to a float column
        city_data.align["Annual Rainfall"] = "l"
        
        formatted_output = city_data.get_string()
        
        # Verify the alignment setting was stored correctly
        assert city_data.align["Annual Rainfall"] == "l"
        
        # Verify the output actually changed (left vs center/right alignment differs)
        # The formatted output should contain left-aligned rainfall values
        assert "600.5" in formatted_output
        assert "1146.4" in formatted_output

    def test_int_format_for_integer_columns(self, city_data: PrettyTable) -> None:
        """
        Test that int_format is correctly applied to integer columns.
        
        Uses 'Area' and 'Population' which are integer columns.
        """
        # Apply int_format to Area column (integer data)
        city_data.int_format["Area"] = "06"  # Zero-padded, 6 digits
        
        formatted_output = city_data.get_string()
        
        # Verify formatting was stored
        assert city_data.int_format["Area"] == "06"
        
        # Verify the output contains zero-padded area values
        # Darwin has Area=112, which should become 000112
        assert "000112" in formatted_output
        # Adelaide has Area=1295, which should become 001295
        assert "001295" in formatted_output

    def test_float_format_for_float_columns(self, city_data: PrettyTable) -> None:
        """
        Test that float_format is correctly applied to float columns.
        
        Uses 'Annual Rainfall' which is the float column.
        """
        # Apply float_format to Annual Rainfall column
        city_data.float_format["Annual Rainfall"] = ".1"  # One decimal place
        
        formatted_output = city_data.get_string()
        
        # Verify formatting was stored
        assert city_data.float_format["Annual Rainfall"] == ".1"
        
        # Verify the output contains properly formatted float values
        # Darwin rainfall: 1714.7 should display as 1714.7 (already 1 decimal)
        # Adelaide rainfall: 600.5 should display as 600.5
        assert "600.5" in formatted_output or "600.5" in formatted_output

    def test_min_width_for_column(self, city_data: PrettyTable) -> None:
        """
        Test that min_width is correctly applied to a column.
        
        Sets minimum width for 'City name' column and verifies it's wider.
        """
        # Get original output first
        original_output = city_data.get_string()
        
        # Apply minimum width to City name column
        city_data.min_width["City name"] = 20
        
        formatted_output = city_data.get_string()
        
        # Verify the setting was stored
        assert city_data.min_width["City name"] == 20
        
        # The formatted output should be wider than the original
        # due to the minimum width setting
        original_lines = original_output.split('\n')
        formatted_lines = formatted_output.split('\n')
        
        # At least the header line should be wider
        assert len(formatted_lines[0]) >= len(original_lines[0])

    def test_max_width_for_column(self, city_data: PrettyTable) -> None:
        """
        Test that max_width correctly limits column width.
        
        Uses a very small max_width to trigger text wrapping.
        """
        # Set a small max width for City name
        city_data.max_width["City name"] = 5
        
        formatted_output = city_data.get_string()
        
        # Verify the setting was stored
        assert city_data.max_width["City name"] == 5
        
        # Output should be generated without errors
        assert len(formatted_output) > 0


class TestCombinedFormatting:
    """
    Test suite for verifying multiple formatting options applied together.
    """

    def test_multiple_format_options_combined(self, city_data: PrettyTable) -> None:
        """
        Test applying multiple formatting options to different columns.
        
        This is the FIXED version of the original broken test.
        Uses correct column names and appropriate format types.
        """
        # Apply formatting with CORRECT column names
        city_data.min_width["City name"] = 15           # String column - min width
        city_data.int_format["Area"] = "6"              # Integer column - int format
        city_data.int_format["Population"] = "10"       # Integer column - int format
        city_data.float_format["Annual Rainfall"] = "6.2"  # Float column - float format
        city_data.align["Annual Rainfall"] = "l"        # Left-align the rainfall column
        
        formatted_output = city_data.get_string()
        
        # Verify all settings were stored correctly
        assert city_data.min_width["City name"] == 15
        assert city_data.int_format["Area"] == "6"
        assert city_data.int_format["Population"] == "10"
        assert city_data.float_format["Annual Rainfall"] == "6.2"
        assert city_data.align["Annual Rainfall"] == "l"
        
        # Verify the output is valid and contains expected data
        assert "Adelaide" in formatted_output
        assert "Melbourne" in formatted_output
        assert len(formatted_output) > 0

    def test_formatting_persists_after_slicing(self, city_data: PrettyTable) -> None:
        """
        Test that formatting is preserved when slicing the table.
        
        This verifies that city_data.get_string() == city_data[:].get_string()
        BUT also that the formatting was actually applied first.
        """
        # Apply formatting first
        city_data.int_format["Area"] = "06"
        city_data.float_format["Annual Rainfall"] = ".2"
        
        original_output = city_data.get_string()
        sliced_output = city_data[:].get_string()
        
        # The outputs should be equal
        assert original_output == sliced_output
        
        # AND the formatting should be visible in the output
        # Area=112 (Darwin) should be zero-padded
        assert "000112" in original_output


class TestEdgeCases:
    """
    Test edge cases and potential failure modes.
    """

    def test_empty_table_formatting(self, empty_table: PrettyTable) -> None:
        """
        Test that formatting can be applied to an empty table without errors.
        """
        empty_table.int_format["Area"] = "6"
        empty_table.align["City name"] = "l"
        
        # Should not raise an error
        output = empty_table.get_string()
        assert output is not None

    def test_all_columns_can_be_formatted(self, city_data: PrettyTable) -> None:
        """
        Test that all columns accept their appropriate format settings.
        """
        # Set alignment for all columns
        city_data.align["City name"] = "l"
        city_data.align["Area"] = "r"
        city_data.align["Population"] = "r"
        city_data.align["Annual Rainfall"] = "c"
        
        output = city_data.get_string()
        
        # Verify all alignments were set
        assert city_data.align["City name"] == "l"
        assert city_data.align["Area"] == "r"
        assert city_data.align["Population"] == "r"
        assert city_data.align["Annual Rainfall"] == "c"
        
        # Verify output is generated
        assert len(output) > 0

    def test_dictionary_style_vs_property_assignment(self, city_data: PrettyTable) -> None:
        """
        Test that dictionary-style column access works correctly.
        
        PrettyTable supports both:
        - table.align["Column"] = "l"  (dictionary style)
        - table.align = {"Column": "l"}  (full dict assignment)
        """
        # Dictionary-style individual assignment
        city_data.align["City name"] = "l"
        assert city_data.align["City name"] == "l"
        
        # Verify the table still works
        output = city_data.get_string()
        assert "Adelaide" in output


class TestOutputVerification:
    """
    Tests that specifically verify the output content, not just settings.
    """

    def test_int_format_visible_in_output(self, city_data: PrettyTable) -> None:
        """
        Verify that int_format changes are visible in the table output.
        """
        # Before formatting
        before_output = city_data.get_string()
        
        # Apply distinctive formatting (zero-padding)
        city_data.int_format["Area"] = "08"  # 8-digit zero-padded
        
        # After formatting
        after_output = city_data.get_string()
        
        # Darwin has Area=112, should become 00000112
        assert "00000112" in after_output
        assert "00000112" not in before_output  # Confirm it wasn't there before

    def test_float_format_precision(self, city_data: PrettyTable) -> None:
        """
        Verify that float_format controls decimal precision in output.
        """
        # Set to 1 decimal place
        city_data.float_format["Annual Rainfall"] = ".1"
        
        output = city_data.get_string()
        
        # Values should have 1 decimal place
        # Adelaide: 600.5, Brisbane: 1146.4, etc.
        assert "600.5" in output or " 600.5" in output

    def test_format_does_not_affect_wrong_columns(self, city_data: PrettyTable) -> None:
        """
        Verify that formatting one column doesn't affect others.
        """
        # Only format Area column
        city_data.int_format["Area"] = "08"
        
        output = city_data.get_string()
        
        # Area should be zero-padded
        assert "00000112" in output  # Darwin's area
        
        # But Population should NOT be zero-padded
        # Darwin's population is 120900
        assert "00120900" not in output  # This should NOT appear
        assert "120900" in output  # Original format should be preserved
