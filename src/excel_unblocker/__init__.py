"""
Excel Unblocker - Remove sheet-level protection from authorized Excel files.

A utility for removing worksheet protection flags from legacy Excel `.xlsx` files,
intended for authorized internal use to facilitate logic extraction, modernization,
and ETL pipeline integration.

Features:
    - Removes worksheet-level protection flags
    - Preserves all formulas, data, and formatting
    - Processes multiple sheets in a single operation
    - Provides detailed reporting with timestamps

Important:
    - For authorized internal use only
    - Does NOT bypass file-level encryption
    - Does NOT recover passwords

Example:
    >>> from excel_unblocker import unblock_excel
    >>> from pathlib import Path
    >>> unblock_excel(
    ...     input_path=Path("protected.xlsx"),
    ...     output_path=Path("unprotected.xlsx"),
    ...     verbose=True
    ... )
"""

__version__ = "0.1.0"
__author__ = "Skolleigen"
__license__ = "MIT"

from excel_unblocker.unblocker import unblock_excel

__all__ = ["unblock_excel", "__version__", "__author__", "__license__"]
