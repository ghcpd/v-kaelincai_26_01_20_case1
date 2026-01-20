"""
Interactive demonstration of the PrettyTable Issue #424 fix.

This script shows the difference between correct and incorrect column formatting,
demonstrating why using proper column names and assertions is critical.
"""

from prettytable import PrettyTable


def print_separator(title=""):
    """Print a visual separator."""
    print("\n" + "=" * 80)
    if title:
        print(f" {title}")
        print("=" * 80)
    print()


def create_city_table():
    """Create a fresh city data table."""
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
    
    return table


def demo_original_table():
    """Show the original table without any formatting."""
    print_separator("ORIGINAL TABLE - No Formatting Applied")
    
    table = create_city_table()
    print(table)
    
    print("\nColumn names available:", table.field_names)


def demo_broken_formatting():
    """Demonstrate the broken test with wrong column names."""
    print_separator("BROKEN APPROACH - Using Wrong Column Names")
    
    table = create_city_table()
    
    print("Attempting to apply formatting with INCORRECT column names:")
    print('  city_data.align["Rainfall"] = "l"           # ❌ Should be "Annual Rainfall"')
    print('  city_data.max_width["Name"] = 10            # ❌ Should be "City name"')
    print('  city_data.float_format["Area"] = "2.2"      # ❌ Area is int, not float')
    print('  city_data.int_format["Population"] = "4"    # ✅ This one is correct\n')
    
    # Apply the broken formatting
    table.align["Rainfall"] = "l"  # Wrong name
    table.max_width["Name"] = 10  # Wrong name
    table.float_format["Area"] = "2.2"  # Wrong type
    table.int_format["Population"] = "4"  # Correct
    
    print("Result:")
    print(table)
    
    print("\n⚠️  PROBLEM DETECTED:")
    print("   - The table looks exactly the same as the original!")
    print("   - The formatting was NOT applied because column names were wrong")
    print("   - But no error was raised - it failed silently")
    
    print("\nAttribute dictionaries after broken assignment:")
    print(f"   align = {dict(table.align)}")
    print(f"   max_width = {dict(table.max_width)}")
    print(f"   float_format = {dict(table.float_format)}")
    print(f"   int_format = {dict(table.int_format)}")
    
    print("\n⚠️  Notice: The dictionaries contain the wrong column names!")
    print("   They're stored but have no effect on the output.")


def demo_fixed_formatting():
    """Demonstrate the correct approach with proper column names."""
    print_separator("FIXED APPROACH - Using Correct Column Names")
    
    table = create_city_table()
    
    print("Applying formatting with CORRECT column names:")
    print('  city_data.min_width["City name"] = 15               # ✅ Correct name')
    print('  city_data.int_format["Area"] = "6"                  # ✅ Correct type for int')
    print('  city_data.float_format["Annual Rainfall"] = "6.2"   # ✅ Correct name & type')
    print('  city_data.int_format["Population"] = "10"           # ✅ Correct')
    print('  city_data.align["Annual Rainfall"] = "l"            # ✅ Correct name\n')
    
    # Apply the fixed formatting
    table.min_width["City name"] = 15
    table.int_format["Area"] = "6"
    table.float_format["Annual Rainfall"] = "6.2"
    table.int_format["Population"] = "10"
    table.align["Annual Rainfall"] = "l"
    
    print("Result:")
    print(table)
    
    print("\n✅ SUCCESS - Formatting Applied Correctly:")
    print("   - City name column is at least 15 characters wide")
    print("   - Area values are formatted with width 6")
    print("   - Annual Rainfall shows exactly 2 decimal places (600.50, not 600.5)")
    print("   - Annual Rainfall is left-aligned")
    print("   - Population values are formatted with width 10")


def demo_before_after_comparison():
    """Show side-by-side comparison of original vs formatted."""
    print_separator("BEFORE vs AFTER COMPARISON")
    
    original = create_city_table()
    formatted = create_city_table()
    
    # Apply formatting to the formatted table
    formatted.float_format["Annual Rainfall"] = "6.2"
    formatted.align["Annual Rainfall"] = "l"
    
    print("BEFORE (No Formatting):")
    print(original)
    
    print("\n" + "-" * 80 + "\n")
    
    print("AFTER (With float_format and alignment):")
    print(formatted)
    
    print("\n✅ Key Differences:")
    print("   - Annual Rainfall now shows 2 decimal places consistently")
    print("   - Annual Rainfall is left-aligned instead of centered")


def demo_assertion_comparison():
    """Show the difference between weak and strong assertions."""
    print_separator("ASSERTION COMPARISON - Weak vs Strong")
    
    table = create_city_table()
    
    print("Scenario: Apply formatting with WRONG column names\n")
    
    # Apply wrong column name
    table.align["Rainfall"] = "l"  # Wrong!
    
    print('Test 1: Weak Assertion (from broken test)')
    print('  assert city_data.get_string() == city_data[:].get_string()')
    
    result = table.get_string() == table[:].get_string()
    print(f'  Result: {result} ✅ (But this is a FALSE POSITIVE!)')
    print('  Why it passes: Both sides return the same unformatted table\n')
    
    print('Test 2: Strong Assertion (from fixed test)')
    print('  assert "600.50" in city_data.get_string()')
    
    result = "600.50" in table.get_string()
    print(f'  Result: {result} ❌ (CORRECTLY FAILS!)')
    print('  Why it fails: Formatting was not applied, so "600.50" is not in output')
    print('  (Output contains "600.5" instead, without the trailing zero)\n')
    
    print("✅ Conclusion:")
    print("   - Weak assertions can give false positives")
    print("   - Strong assertions verify actual behavior")
    print("   - Always check the actual output, not just object equality")


def demo_correct_vs_incorrect_api():
    """Show correct API usage patterns."""
    print_separator("API USAGE PATTERNS")
    
    table = create_city_table()
    
    print("Available column names (from table.field_names):")
    for i, name in enumerate(table.field_names, 1):
        print(f'  {i}. "{name}"')
    
    print("\n❌ INCORRECT Usage (common mistakes):")
    incorrect_examples = [
        ('table.align["Rainfall"] = "l"', '"Rainfall" is not a column name'),
        ('table.align["Name"] = "l"', '"Name" is not a column name'),
        ('table.float_format["Area"] = "2.2"', 'Area is integer, not float'),
        ('table.float_format["Population"] = "4.0"', 'Population is integer, not float'),
    ]
    
    for code, reason in incorrect_examples:
        print(f'  {code:<45} # ❌ {reason}')
    
    print("\n✅ CORRECT Usage:")
    correct_examples = [
        ('table.align["City name"] = "l"', 'Exact column name'),
        ('table.align["Annual Rainfall"] = "l"', 'Full column name, not abbreviated'),
        ('table.int_format["Area"] = "6"', 'int_format for integer column'),
        ('table.int_format["Population"] = "10"', 'int_format for integer column'),
        ('table.float_format["Annual Rainfall"] = "6.2"', 'float_format for float column'),
    ]
    
    for code, reason in correct_examples:
        print(f'  {code:<50} # ✅ {reason}')


def demo_type_matching():
    """Demonstrate the importance of matching format types to data types."""
    print_separator("FORMAT TYPE MATCHING")
    
    print("Data types in our table:")
    print('  - City name: string')
    print('  - Area: INTEGER')
    print('  - Population: INTEGER')
    print('  - Annual Rainfall: FLOAT')
    
    print("\n❌ Using wrong format type:")
    table1 = create_city_table()
    table1.float_format["Area"] = "6.2"  # Wrong! Area is int
    print('  table.float_format["Area"] = "6.2"  # Area is int, not float')
    print("  Result:")
    print(table1)
    print("  ⚠️  Area values don't show decimals because float_format doesn't apply to integers")
    
    print("\n✅ Using correct format type:")
    table2 = create_city_table()
    table2.int_format["Area"] = "6"  # Correct! Area is int
    table2.float_format["Annual Rainfall"] = "6.2"  # Correct! Rainfall is float
    print('  table.int_format["Area"] = "6"')
    print('  table.float_format["Annual Rainfall"] = "6.2"')
    print("  Result:")
    print(table2)
    print("  ✅ Both formats applied correctly to their respective column types")


def main():
    """Run all demonstrations."""
    print("\n" + "╔" + "═" * 78 + "╗")
    print("║" + " " * 78 + "║")
    print("║" + "  PrettyTable Issue #424: Test Quality Fix Demonstration".center(78) + "║")
    print("║" + "  Showing correct vs incorrect column formatting approaches".center(78) + "║")
    print("║" + " " * 78 + "║")
    print("╚" + "═" * 78 + "╝")
    
    demos = [
        ("1. Original Table", demo_original_table),
        ("2. Broken Formatting (Wrong Column Names)", demo_broken_formatting),
        ("3. Fixed Formatting (Correct Column Names)", demo_fixed_formatting),
        ("4. Before/After Comparison", demo_before_after_comparison),
        ("5. Assertion Comparison", demo_assertion_comparison),
        ("6. API Usage Patterns", demo_correct_vs_incorrect_api),
        ("7. Type Matching", demo_type_matching),
    ]
    
    for title, demo_func in demos:
        demo_func()
        input("\nPress Enter to continue to the next demonstration...")
    
    print_separator("SUMMARY")
    print("Key Takeaways:")
    print()
    print("1. ✅ Always use EXACT column names from table.field_names")
    print("2. ✅ Match format types to data types (int_format for ints, float_format for floats)")
    print("3. ✅ Verify ACTUAL OUTPUT, not just object equality")
    print("4. ✅ PrettyTable silently accepts invalid column names - be careful!")
    print("5. ✅ Strong assertions prevent false positives in tests")
    print()
    print("For more details, see:")
    print("  - README.md: Quick start and usage guide")
    print("  - SOLUTION.md: Detailed analysis and explanation")
    print("  - tests/test_fixed.py: Comprehensive test suite")
    print()


if __name__ == "__main__":
    main()
