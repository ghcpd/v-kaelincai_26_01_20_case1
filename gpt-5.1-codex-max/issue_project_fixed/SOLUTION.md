# Solution Notes

## Root cause analysis

- The broken test in the original project set formatting on non-existent columns (for example `Rainfall` and `Name`), so PrettyTable left the real columns untouched.
- Assertions only compared two stringified tables built from the same object, so they passed even though formatting never changed the rendered output.
- Because of these two issues, the test suite could not detect regressions in alignment, integer padding, or float precision.

## Fix implemented

- Added new pytest cases in `tests/test_fixed.py` that use valid column names: `City name`, `Area`, `Population`, and `Annual Rainfall`.
- Asserted on the **exact rendered table strings**, guaranteeing that padding, alignment, and precision are visible in the output.
- Covered two API styles:
  - Per-column dictionary access (`table.align["City name"]`, `table.int_format[...]`, `table.float_format[...]`).
  - Whole-table assignment (`table.align = "l"`, `table.int_format = "07"`, `table.float_format = "0.1"`).

## Testing strategy

- `test_formatting_applies_to_known_columns` builds a baseline table, applies per-column formatting, and compares the full rendered table to the expected formatted output (e.g., `01158259`, `600.50`).
- `test_global_format_shortcuts_apply` uses the broadcast setters to ensure they apply to every numeric column and verifies the resulting table string.
- Both tests fail if any column name is misspelled or if PrettyTable stops applying the formatting, preventing the previous false positives.

## How to run

```bash
pip install -r requirements.txt
pytest tests/ -v
```

## Lessons learned

- Tests must assert on user-visible effects (rendered strings) rather than internal equality checks.
- Using real column names is essential when APIs silently ignore unknown keys; otherwise regressions slip through undetected.
