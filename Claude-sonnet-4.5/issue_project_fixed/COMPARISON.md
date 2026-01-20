# Broken vs Fixed: Side-by-Side Comparison

This document provides a direct comparison between the broken test and the fixed test to clearly illustrate the issues and solutions.

---

## Test Code Comparison

### ❌ BROKEN TEST (Original)

```python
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
    
    # These assignments silently fail because the columns don't exist!
    city_data.align["Rainfall"] = "l"           # ❌ Wrong column name
    city_data.max_width["Name"] = 10            # ❌ Wrong column name
    city_data.int_format["Population"] = "4"    # ✅ Correct
    city_data.float_format["Area"] = "2.2"      # ❌ Wrong type (Area is int)
    
    # This assertion always passes but doesn't verify formatting was applied
    assert city_data.get_string() == city_data[:].get_string()
```

**Why It's Broken:**
1. Uses `"Rainfall"` instead of `"Annual Rainfall"`
2. Uses `"Name"` instead of `"City name"`
3. Uses `float_format` on integer column `Area`
4. Assertion only checks object equality, not actual output

---

### ✅ FIXED TEST (Corrected)

```python
def test_set_format_for_multiple_columns(self, city_data: PrettyTable) -> None:
    """
    Test setting formatting options for multiple columns simultaneously.
    
    This is the corrected version of the originally broken test.
    It uses correct column names and verifies actual output.
    """
    # Set formatting options using CORRECT column names
    city_data.min_width["City name"] = 15               # ✅ Correct name
    city_data.int_format["Area"] = "6"                  # ✅ Correct type
    city_data.float_format["Annual Rainfall"] = "6.2"   # ✅ Correct name & type
    city_data.int_format["Population"] = "10"           # ✅ Correct
    city_data.align["Annual Rainfall"] = "l"            # ✅ Correct name
    
    result = city_data.get_string()
    
    # Verify the formatting was actually applied
    expected = """+-----------------+--------+------------+-----------------+
|    City name    |  Area  | Population | Annual Rainfall |
+-----------------+--------+------------+-----------------+
|     Adelaide    |   1295 |    1158259 | 600.50          |
|     Brisbane    |   5905 |    1857594 | 1146.40         |
|      Darwin     |    112 |     120900 | 1714.70         |
|      Hobart     |   1357 |     205556 | 619.50          |
|      Sydney     |   2058 |    4336374 | 1214.80         |
|    Melbourne    |   1566 |    3806092 | 646.90          |
|      Perth      |   5386 |    1554769 | 869.40          |
+-----------------+--------+------------+-----------------+"""
    
    assert result == expected
```

**Why It's Fixed:**
1. Uses correct column name `"Annual Rainfall"`
2. Uses correct column name `"City name"`
3. Uses `int_format` for integer column `Area`
4. Assertion verifies complete formatted output
5. Checks specific values like `"600.50"` (2 decimal places)

---

## Line-by-Line Comparison

| Aspect | Broken | Fixed | Notes |
|--------|--------|-------|-------|
| **Column Name 1** | `"Rainfall"` | `"Annual Rainfall"` | Must match header exactly |
| **Column Name 2** | `"Name"` | `"City name"` | Must match header exactly |
| **Column Name 3** | `"Population"` | `"Population"` | Both correct |
| **Format Type 1** | `float_format["Area"]` | `int_format["Area"]` | Area is integer |
| **Format Type 2** | N/A | `float_format["Annual Rainfall"]` | Rainfall is float |
| **Assertion Type** | Object equality | Output verification | Fixed verifies actual content |
| **Assertion Detail** | Compares objects | Checks specific values | Fixed checks "600.50", etc. |

---

## Data Structure Reference

```python
CITY_DATA_HEADER = ["City name", "Area", "Population", "Annual Rainfall"]
#                    ^^^^^^^^^^^  ^^^^^^  ^^^^^^^^^^^^  ^^^^^^^^^^^^^^^^^
#                    String       Int     Int           Float

CITY_DATA = [
    ["Adelaide", 1295, 1158259, 600.5],
    #            ^^^^  ^^^^^^^^  ^^^^^
    #            int   int       float
]
```

**Available Column Names (from `table.field_names`):**
- ✅ `"City name"` (not "Name")
- ✅ `"Area"`
- ✅ `"Population"`
- ✅ `"Annual Rainfall"` (not "Rainfall")

---

## Output Comparison

### Broken Test Output

The broken test produces output that looks like this:

```
+-------------+------+------------+-----------------+
|  City name  | Area | Population | Annual Rainfall |
+-------------+------+------------+-----------------+
|   Adelaide  | 1295 |   1158259  |      600.5      |
|   Brisbane  | 5905 |   1857594  |     1146.4      |
|    Darwin   | 112  |   120900   |     1714.7      |
...
```

**Problems:**
- No 2 decimal places on floats (600.5 instead of 600.50)
- Column widths not customized
- Alignment not customized
- Formatting options had NO EFFECT

### Fixed Test Output

The fixed test produces output that looks like this:

```
+-----------------+--------+------------+-----------------+
|    City name    |  Area  | Population | Annual Rainfall |
+-----------------+--------+------------+-----------------+
|     Adelaide    |   1295 |    1158259 | 600.50          |
|     Brisbane    |   5905 |    1857594 | 1146.40         |
|      Darwin     |    112 |     120900 | 1714.70         |
...
```

**Improvements:**
- ✅ Exactly 2 decimal places (600.50, not 600.5)
- ✅ City name column is wider (min_width=15)
- ✅ Area formatted with width 6
- ✅ Population formatted with width 10
- ✅ Annual Rainfall left-aligned
- ✅ All formatting options APPLIED CORRECTLY

---

## Assertion Comparison

### Broken Assertion

```python
assert city_data.get_string() == city_data[:].get_string()
```

**What This Checks:**
- Whether the table equals a sliced copy of itself
- Always returns `True` because slicing returns identical formatting
- Doesn't verify that formatting was applied
- Doesn't check actual output content

**Why It's Weak:**
- False positive: passes even when formatting fails
- No verification of specific values
- No check for decimal places, alignment, or width

### Fixed Assertion

```python
result = city_data.get_string()

expected = """+-----------------+--------+------------+-----------------+
|    City name    |  Area  | Population | Annual Rainfall |
+-----------------+--------+------------+-----------------+
|     Adelaide    |   1295 |    1158259 | 600.50          |
...
+-----------------+--------+------------+-----------------+"""

assert result == expected
```

**What This Checks:**
- Exact formatted output string
- Specific values like "600.50" (2 decimals)
- Column widths and alignment
- Complete table structure

**Why It's Strong:**
- Catches formatting failures
- Verifies specific output characteristics
- Fails if formatting not applied
- No false positives

---

## Column Name Issues

### The Problem

PrettyTable's API design:

```python
table = PrettyTable(["City name", "Area"])

# This DOESN'T raise an error!
table.align["NonExistent"] = "l"

# The attribute is stored but has no effect
print(table.align)  
# Output: {'City name': 'c', 'Area': 'c', 'NonExistent': 'l'}
```

### Broken Test Example

```python
# Table has column "Annual Rainfall"
city_data.align["Rainfall"] = "l"  # ❌ "Rainfall" doesn't exist

# Result: Silently added to dict, but NO EFFECT on output
print(city_data.align)
# {'City name': 'c', 'Area': 'c', 'Population': 'c', 
#  'Annual Rainfall': 'c', 'Rainfall': 'l'}
#                      ^^^^^^^^^^^^ This has no effect!
```

### Fixed Test Example

```python
# Table has column "Annual Rainfall"
city_data.align["Annual Rainfall"] = "l"  # ✅ Correct name

# Result: Applied to actual column, AFFECTS output
print(city_data.align)
# {'City name': 'c', 'Area': 'c', 'Population': 'c', 
#  'Annual Rainfall': 'l'}
#  ^^^^^^^^^^^^^^^^^ This is applied to the column!
```

---

## Type Matching Issues

### Broken: Wrong Format Type

```python
# Area column contains integers: 1295, 5905, 112, etc.
city_data.float_format["Area"] = "2.2"  # ❌ Wrong!
```

**Result:** No error, but formatting not applied because:
- `Area` values are integers
- `float_format` only applies to float columns
- Output shows: `1295` (not `1295.00`)

### Fixed: Correct Format Type

```python
# Area column contains integers
city_data.int_format["Area"] = "6"  # ✅ Correct!

# Annual Rainfall column contains floats
city_data.float_format["Annual Rainfall"] = "6.2"  # ✅ Correct!
```

**Result:** Formatting applied correctly:
- `Area` uses integer formatting
- `Annual Rainfall` uses float formatting with 2 decimals
- Output shows: `600.50` (not `600.5`)

---

## Summary Table

| Issue | Broken Test | Fixed Test | Impact |
|-------|-------------|------------|--------|
| Column name "Rainfall" | Used | Not used | Silent failure |
| Column name "Annual Rainfall" | Not used | Used | Formatting applied |
| Column name "Name" | Used | Not used | Silent failure |
| Column name "City name" | Not used | Used | Formatting applied |
| float_format on int column | Yes | No | Type mismatch |
| int_format on int column | Partial | Yes | Correct type |
| float_format on float column | No | Yes | Correct type |
| Assertion checks output | No | Yes | Verifies behavior |
| Assertion checks values | No | Yes | Catches errors |
| Test result | False positive | True positive | Reliability |

---

## Key Takeaways

1. **Exact Names Matter**
   - ❌ `"Rainfall"` ≠ `"Annual Rainfall"`
   - ❌ `"Name"` ≠ `"City name"`
   - ✅ Use `table.field_names` to get exact names

2. **Type Matching Required**
   - ❌ `float_format` on integer columns has no effect
   - ✅ `int_format` for integers, `float_format` for floats

3. **Strong Assertions Essential**
   - ❌ Object equality can give false positives
   - ✅ Verify actual output content and specific values

4. **Silent Failures Are Dangerous**
   - PrettyTable accepts invalid column names without error
   - Tests must verify behavior, not just API calls
   - Always check that formatting actually appears in output

---

**Related Files:**
- [tests/test_fixed.py](tests/test_fixed.py) - Complete fixed test suite
- [SOLUTION.md](SOLUTION.md) - Detailed analysis
- [README.md](README.md) - Quick start guide
