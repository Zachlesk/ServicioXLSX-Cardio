from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
import os
from app.core.config import UPLOAD_DIR

router = APIRouter(prefix="/excel", tags=["Excel"])

@router.get("/download/{file_id}")
def download_excel(file_id: str):
    path = os.path.join(UPLOAD_DIR, f"{file_id}.xlsx")

    if not os.path.exists(path):
        raise HTTPException(404, "Archivo no encontrado")

    return FileResponse(
        path,
        filename=f"{file_id}.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
