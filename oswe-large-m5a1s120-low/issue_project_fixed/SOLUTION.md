# SOLUTION — PrettyTable Issue #424 (Test Quality Fix)

## 🔎 Root Cause Analysis

| Symptom | Root Cause |
| --- | --- |
| Tests passed even when formatting wasn’t applied | Assertions only compared `table.get_string()` to `table[:].get_string()` — both produce identical output regardless of formatting |
| Wrong column names went unnoticed | `PrettyTable` stores formatting in dict-like attributes and **silently accepts unknown keys** (e.g., `align["Rainfall"]`) |
| Type mismatch ignored | Using `float_format` on an integer column (`"Area"`) doesn’t raise, but also doesn’t format correctly |

**Key insight:** The absence of exceptions is **not evidence** of correct formatting. You must assert on the **rendered string**.

## 🎯 Fix Strategy

1. **Use correct field names** from `CITY_DATA_HEADER`: `"City name"`, `"Area"`, `"Population"`, `"Annual Rainfall"`
2. **Match format methods to column types**:
   - `int_format` → `"Area"`, `"Population"`
   - `float_format` → `"Annual Rainfall"`
3. **Assert rendered output**, not object identity:
   - Compare full table string against a known-good expected string
   - Ensure formatted output differs from baseline when formatting applied
4. **Expose silent failures**:
   - Demonstrate that bad keys appear in `table.align` but don’t affect output
5. **Cover multiple API patterns**:
   - Bulk alignment (`table.align = "r"`) plus per-column overrides
   - Slices (`table[:3]`) preserve formatting

## 🔧 What Was Changed

- **Added** `issue_project_fixed/` with `tests/` and documentation
- **Created** `tests/test_fixed.py`:
  - `test_formatting_applied_with_correct_columns` asserts the **entire** formatted table
  - `test_nonexistent_columns_do_not_change_output` ensures broken keys don’t change output and are detectable
  - `test_slice_preserves_formatting_effects` prevents false-positive slice equality
  - `test_api_patterns_align_all_then_override` covers dict assignment vs bulk API
  - `test_int_vs_float_format_types` validates type-specific formatting
  - Parameterized `test_per_column_format_application` checks each column individually
- **Shared fixtures** in `tests/conftest.py` with canonical data and a builder helper
- **Documented** the fix in `README.md` and this `SOLUTION.md`

## 🧪 Testing Strategy

Run:
```bash
cd issue_project_fixed
pip install -r requirements.txt
pytest -v
```

### Coverage highlights
- **Baseline vs formatted** output comparison to catch silent failures
- **Non-existent columns** present in attribute dicts but absent from `field_names`
- **Slices** verified to carry formatting (guards against previous equality-only checks)
- **API variants** (bulk `align` + per-column override) verified for alignment behavior
- **Type-appropriate** formatting specs asserted via regex and full-table comparisons

## 📌 Key Code Snippets

```python
# Apply correct formatting
pt.min_width["City name"] = 15
pt.int_format["Area"] = "6"
pt.int_format["Population"] = "10"
pt.float_format["Annual Rainfall"] = "6.2"
pt.align["Annual Rainfall"] = "l"

# Assert on rendered output (trimmed)
assert pt.get_string() == EXPECTED_FORMATTED_TABLE

# Detect silent acceptance of bad columns
pt.align["Rainfall"] = "l"          # wrong name
pt.max_width["Name"] = 10            # wrong name
assert pt.get_string() == EXPECTED_BASELINE_TABLE
assert "Rainfall" in pt.align and "Rainfall" not in pt.field_names
```

## ✅ Verification Checklist

- ✅ Correct column names used
- ✅ Type-appropriate formatters applied
- ✅ Assertions validate real output (full table + regex fragments)
- ✅ Silent failures exposed and tested
- ✅ Multiple API usage patterns covered
- ✅ `pytest -v` passes
- ✅ Documentation provided (`README.md`, `SOLUTION.md`)
- ✅ Dependencies declared (`requirements.txt`)

## 💡 Lessons Learned

- **Output-based assertions** are essential for formatting/features that don’t raise errors
- **Silent acceptance** in library APIs necessitates **negative tests** (broken inputs) to avoid false positives
- **Parameterized tests** help ensure each column’s formatting is independently verified
- Avoid relying on **object equality or slicing** when testing formatting; always inspect the rendered form

## 🔭 Preventing Similar Issues

- Add **regression tests** that intentionally use wrong field names and verify no output change
- Prefer **string/regex assertions** for renderers; avoid indirect signals
- When an API silently accepts unknown keys, explicitly check `field_names` vs formatting dict keys
- Keep **fixtures** centralized to avoid name mismatches across tests
