from pathlib import Path
from excel_unblocker.unblocker import unblock_excel

INPUT_FILE = Path(
    "samples/SIMULADOR ANALISIS FINANCIERO - ANALISIS DE CREDITO.xlsx"
)

OUTPUT_FILE = Path(
    "output/SIMULADOR_ANALISIS_FINANCIERO_UNPROTECTED.xlsx"
)

unblock_excel(INPUT_FILE, OUTPUT_FILE)
