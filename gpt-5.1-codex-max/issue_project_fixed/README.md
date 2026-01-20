# issue_project_fixed

A minimal reproduction of PrettyTable formatting tests after fixing the broken coverage in the original `issue_project` suite. The new tests validate that alignment and numeric formatting are applied using real column names instead of silently ignored ones.

## Quick start

1. Create and activate a virtual environment (optional):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the tests:
   ```bash
   pytest tests/ -v
   ```

## What changed

- Added focused pytest cases that assert the actual rendered PrettyTable output, not just object equality.
- Used the real column names (`City name`, `Area`, `Population`, `Annual Rainfall`) so formatting calls are effective.
- Covered both per-column and global formatting APIs (dictionary access vs. whole-table assignment).

## Verifying the fix

- The formatted output now shows padded integers (e.g., `01158259`) and controlled float precision (e.g., `600.50`).
- Tests fail if a column name is misspelled or if formatting stops applying, preventing false positives.
