from pathlib import Path
from datetime import datetime
from openpyxl import load_workbook


def unblock_excel(
    input_path: Path,
    output_path: Path,
    verbose: bool = True,
) -> None:
    """
    Removes sheet-level protection from all worksheets in an Excel file.

    Intended for authorized internal legacy files only.
    Does NOT bypass file-level encryption.
    """

    wb = load_workbook(input_path)

    unprotected_sheets = []

    for sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        if sheet.protection.sheet:
            sheet.protection.sheet = False
            unprotected_sheets.append(sheet_name)

    wb.save(output_path)

    if verbose:
        print("=== Excel Unblocker Report ===")
        print(f"Input file : {input_path}")
        print(f"Output file: {output_path}")
        print(f"Sheets unprotected ({len(unprotected_sheets)}):")
        for name in unprotected_sheets:
            print(f"  - {name}")
        print(f"UTC Timestamp: {datetime.utcnow().isoformat()}Z")
