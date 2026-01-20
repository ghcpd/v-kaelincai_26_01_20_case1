"""
Simple demonstration script for PrettyTable Issue #424

This script shows the difference between using correct and incorrect column names
when setting formatting options in PrettyTable.
"""

from prettytable import PrettyTable


def main():
    # Create the table with Australian capital city data
    table = PrettyTable(["City name", "Area", "Population", "Annual Rainfall"])
    
    data = [
        ["Adelaide", 1295, 1158259, 600.5],
        ["Brisbane", 5905, 1857594, 1146.4],
        ["Darwin", 112, 120900, 1714.7],
        ["Hobart", 1357, 205556, 619.5],
        ["Sydney", 2058, 4336374, 1214.8],
        ["Melbourne", 1566, 3806092, 646.9],
        ["Perth", 5386, 1554769, 869.4],
    ]
    
    for row in data:
        table.add_row(row)
    
    print("=" * 80)
    print("ORIGINAL TABLE (No formatting)")
    print("=" * 80)
    print(table)
    
    # BROKEN: Using wrong column names (from Issue #424)
    print("\n" + "=" * 80)
    print("BROKEN: Attempting to format with WRONG column names")
    print("=" * 80)
    
    table_broken = PrettyTable(["City name", "Area", "Population", "Annual Rainfall"])
    for row in data:
        table_broken.add_row(row)
    
    print("\nAttempting to set formatting with wrong column names:")
    print("  - align['Rainfall'] = 'l'  (wrong column name)")
    print("  - max_width['Name'] = 10   (wrong column name)")
    print("  - float_format['Area'] = '2.2'  (wrong format type)")
    
    # These will silently fail or be ignored
    table_broken.align["Rainfall"] = "l"  # Wrong column name
    table_broken.max_width["Name"] = 10  # Wrong column name
    table_broken.float_format["Area"] = "2.2"  # Wrong: Area is int
    
    print("\nResult (formatting NOT applied because column names are wrong):")
    print(table_broken)
    print("\n[WARNING] Notice: The table looks the same! The formatting was not applied.")
    
    # FIXED: Using correct column names
    print("\n" + "=" * 80)
    print("FIXED: Using CORRECT column names")
    print("=" * 80)
    
    table_fixed = PrettyTable(["City name", "Area", "Population", "Annual Rainfall"])
    for row in data:
        table_fixed.add_row(row)
    
    print("\nSetting formatting with correct column names:")
    print("  - Using actual column names from the data")
    print("  - Matching format types to data types")
    print("  - Setting appropriate widths and alignment")
    
    table_fixed.min_width["City name"] = 15
    table_fixed.int_format["Area"] = "6"
    table_fixed.float_format["Annual Rainfall"] = "6.2"
    table_fixed.align["Annual Rainfall"] = "l"
    
    print("\nResult (formatting correctly applied):")
    print(table_fixed)
    print("\n[SUCCESS] Notice: The table now has:")
    print("  - City name column is at least 15 characters wide")
    print("  - Area is formatted with width 6")
    print("  - Annual Rainfall shows 2 decimal places (6.2 format)")
    print("  - Annual Rainfall is left-aligned")
    
    # Show the actual attribute dictionaries
    print("\n" + "=" * 80)
    print("DIAGNOSTIC: Attribute dictionaries")
    print("=" * 80)
    print(f"\ntable_broken.align = {dict(table_broken.align)}")
    print(f"table_fixed.align = {dict(table_fixed.align)}")
    print("\nNotice: broken version has non-existent column names in the dict")


if __name__ == "__main__":
    main()
