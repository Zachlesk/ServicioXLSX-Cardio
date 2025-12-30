import pandas as pd
from fastapi import HTTPException
import logging

logger = logging.getLogger(__name__)

REQUIRED_COLUMNS = {
    "tipo_documento",
    "numero_documento",
    "nombre_completo",
    "fecha_nacimiento",
    "eps",
    "regimen",
    "responsable_pago",
    "tipo_atencion",
    "copago",
    "valor_total",
    "saldo_pendiente"
}

def validate_structure(df: pd.DataFrame):
    logger.info(f"[VALIDATE] Columnas recibidas: {list(df.columns)}")

    missing = REQUIRED_COLUMNS - set(df.columns)

    if missing:
        logger.error(f"[VALIDATE] Columnas faltantes: {missing}")
        raise HTTPException(
            status_code=400,
            detail={
                "error": "Estructura del Excel inválida",
                "columnas_leidas": list(df.columns),
                "columnas_faltantes": list(missing)
            }
        )

def validate_rows(df: pd.DataFrame):
    for i, row in df.iterrows():
        fila = i + 2

        if pd.isna(row["numero_documento"]):
            raise HTTPException(400, f"Fila {fila}: número de documento vacío")

        if float(row["copago"]) < 0:
            raise HTTPException(400, f"Fila {fila}: copago negativo")

        if float(row["valor_total"]) <= 0:
            raise HTTPException(400, f"Fila {fila}: valor total inválido")

        if float(row["saldo_pendiente"]) < 0:
            raise HTTPException(400, f"Fila {fila}: saldo pendiente inválido")
