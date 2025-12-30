from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
import os

router = APIRouter(prefix="/excel", tags=["Excel"])

@router.get("/template")
def download_template():
    path = "templates/pacientes_template.xlsx"

    if not os.path.exists(path):
        raise HTTPException(404, "Plantilla no encontrada")

    return FileResponse(
        path,
        filename="pacientes_template.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
