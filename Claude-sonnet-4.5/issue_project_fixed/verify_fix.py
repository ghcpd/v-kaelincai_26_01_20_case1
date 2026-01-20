"""
Quick verification script to confirm the fix is working correctly.

This script runs a subset of tests and shows visual confirmation that
the formatting fixes are properly applied.
"""

from prettytable import PrettyTable


def verify_fix():
    """Run verification checks and display results."""
    
    print("=" * 80)
    print("PrettyTable Issue #424 Fix Verification")
    print("=" * 80)
    print()
    
    # Create test data
    table = PrettyTable(["City name", "Area", "Population", "Annual Rainfall"])
    table.add_row(["Adelaide", 1295, 1158259, 600.5])
    table.add_row(["Brisbane", 5905, 1857594, 1146.4])
    
    print("✓ Step 1: Created test table")
    print()
    
    # Apply formatting with CORRECT column names
    table.min_width["City name"] = 15
    table.int_format["Area"] = "6"
    table.float_format["Annual Rainfall"] = "6.2"
    table.align["Annual Rainfall"] = "l"
    
    print("✓ Step 2: Applied formatting with correct column names:")
    print("    - min_width['City name'] = 15")
    print("    - int_format['Area'] = '6'")
    print("    - float_format['Annual Rainfall'] = '6.2'")
    print("    - align['Annual Rainfall'] = 'l'")
    print()
    
    # Get output
    result = table.get_string()
    
    print("✓ Step 3: Generated formatted output")
    print()
    print(result)
    print()
    
    # Verify formatting was applied
    checks = [
        ("600.50" in result, "Float shows 2 decimal places (600.50)"),
        ("1146.40" in result, "Float shows 2 decimal places (1146.40)"),
        ("Annual Rainfall" in result, "Column header present"),
        (len(result) > 200, "Table has reasonable size"),
    ]
    
    print("✓ Step 4: Verification checks:")
    all_passed = True
    for check, description in checks:
        status = "✓ PASS" if check else "✗ FAIL"
        print(f"    {status}: {description}")
        if not check:
            all_passed = False
    
    print()
    print("=" * 80)
    if all_passed:
        print("✓✓✓ ALL CHECKS PASSED - Fix is working correctly! ✓✓✓")
    else:
        print("✗✗✗ SOME CHECKS FAILED - Please review the output ✗✗✗")
    print("=" * 80)
    print()
    
    return all_passed


def main():
    """Run verification and display instructions."""
    print()
    success = verify_fix()
    
    if success:
        print("Next steps:")
        print("  1. Run full test suite: pytest tests/test_fixed.py -v")
        print("  2. Run interactive demo: python demo_fixed.py")
        print("  3. Read SOLUTION.md for detailed analysis")
        print()
    else:
        print("Please check the installation and try again:")
        print("  pip install -r requirements.txt")
        print()
    
    return 0 if success else 1


if __name__ == "__main__":
    exit(main())
