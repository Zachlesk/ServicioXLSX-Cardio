import pandas as pd
import uuid
import os
import logging

from app.core.config import UPLOAD_DIR
from app.validators.excel_validator import validate_structure, validate_rows

logger = logging.getLogger(__name__)

def save_excel(file_bytes: bytes) -> str:
    file_id = str(uuid.uuid4())
    path = os.path.join(UPLOAD_DIR, f"{file_id}.xlsx")

    logger.info(f"[SAVE] Guardando archivo en: {path}")

    with open(path, "wb") as f:
        f.write(file_bytes)

    logger.info("[SAVE] Archivo guardado correctamente")
    return file_id


def read_and_validate_excel(file_id: str) -> pd.DataFrame:
    path = os.path.join(UPLOAD_DIR, f"{file_id}.xlsx")

    logger.info(f"[READ] Intentando leer archivo: {path}")

    if not os.path.exists(path):
        logger.error("[READ] Archivo no existe")
        raise FileNotFoundError("Archivo no encontrado")

    logger.info(f"[READ] Tamaño archivo (bytes): {os.path.getsize(path)}")

    try:
        xl = pd.ExcelFile(path, engine="openpyxl")
        logger.info(f"[EXCEL] Hojas detectadas: {xl.sheet_names}")
    except Exception as e:
        logger.exception("[EXCEL] Error leyendo el archivo como Excel")
        raise

    df = pd.read_excel(
        path,
        sheet_name=0,
        header=0,
        engine="openpyxl"
    )

    logger.info(f"[DF] Shape inicial: {df.shape}")
    logger.info(f"[DF] Columnas crudas: {list(df.columns)}")

    df.columns = [
        str(col)
        .replace("\ufeff", "")
        .replace("\xa0", " ")
        .strip()
        .lower()
        for col in df.columns
    ]

    logger.info(f"[DF] Columnas normalizadas: {list(df.columns)}")

    if len(df.columns) == 1:
        logger.warning("[DF] Detectada UNA sola columna, intentando split")

        raw_col = df.columns[0]
        logger.warning(f"[DF] Contenido columna única: {raw_col}")

        for sep in ["\t", ";", ","]:
            if sep in raw_col:
                logger.warning(f"[DF] Separador detectado: '{sep}'")
                df = df.iloc[:, 0].astype(str).str.split(sep, expand=True)
                logger.info(f"[DF] Shape tras split: {df.shape}")
                break

    REQUIRED_COLUMNS_LIST = [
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
    ]

    if df.shape[1] == len(REQUIRED_COLUMNS_LIST):
        logger.info("[DF] Reasignando columnas por posición")
        df.columns = REQUIRED_COLUMNS_LIST

    logger.info(f"[DF] Columnas finales: {list(df.columns)}")

    try:
        validate_structure(df)
        validate_rows(df)
    except Exception:
        logger.exception("[VALIDATION] Error validando Excel")
        raise

    logger.info("[SUCCESS] Excel validado correctamente")
    return df
