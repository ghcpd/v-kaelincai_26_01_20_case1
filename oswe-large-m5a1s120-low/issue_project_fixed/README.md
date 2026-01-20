# PrettyTable Issue #424 — Fixed Tests

This project fixes a **test quality defect** where formatting options on a `PrettyTable`
were not truly verified. The original broken test used non-existent column names and
asserted only object equality, producing false positives.

## 🚀 Quick Start

```bash
cd issue_project_fixed
pip install -r requirements.txt
pytest tests/ -v
```

## 🧩 What Was Wrong
- `align["Rainfall"]` / `max_width["Name"]` used **non-existent columns**
- `float_format["Area"]` used the wrong **format type** for an integer column
- Assertion `table.get_string() == table[:].get_string()` always passed, even when
  formatting wasn’t applied

## ✅ What’s Fixed
- Tests now use **correct column names**: `"City name"`, `"Area"`, `"Population"`, `"Annual Rainfall"`
- **Type-appropriate** format specs are applied (`int_format` for ints, `float_format` for floats)
- Assertions validate the **actual rendered table output**, not just object identity
- Additional tests detect **silent acceptance** of bad column names
- Multiple API patterns covered (bulk `align` assignment plus per-column overrides)

## 🔍 Verify the Fix
- `tests/test_fixed.py::TestFormattingBehavior::test_formatting_applied_with_correct_columns`
  asserts the entire formatted table string equals a precomputed expected output
- `tests/test_fixed.py::TestNonexistentColumns::test_nonexistent_columns_do_not_change_output`
  ensures wrong column names do **not** change the output and are still detectable
- Parameterized tests confirm per-column formatting specs are honored

## 📦 Files
- `tests/conftest.py` – shared fixtures and data
- `tests/test_fixed.py` – fixed and enhanced test cases
- `requirements.txt` – dependencies (`prettytable`, `pytest`)

For detailed analysis and rationale, see `SOLUTION.md`.
