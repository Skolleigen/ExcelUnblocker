# Excel Unblocker (ROE Utility)

Small internal utility to remove **sheet-level protection** from authorized
legacy Excel `.xlsx` files.

## Why this exists
Legacy Excel files often become locked due to staff turnover and poor
credential management, blocking automation and system migration.

This tool sanitizes those files for:
- Logic extraction
- Pythonization
- ETL pipelines

## What it does
- Removes worksheet protection flags
- Preserves formulas, data, formats
- Does NOT break file-level encryption

## Usage (CLI)

```bash
python -m excel_unblocker.cli path/to/file.xlsx
