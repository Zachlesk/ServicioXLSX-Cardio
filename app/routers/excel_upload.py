from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.excel_service import save_excel, read_and_validate_excel

router = APIRouter(prefix="/excel", tags=["Excel"])

@router.post("/upload")
async def upload_excel(file: UploadFile = File(...)):
    if not file.filename.endswith((".xlsx", ".xls")):
        raise HTTPException(400, "Archivo no es Excel")

    file_id = save_excel(await file.read())
    read_and_validate_excel(file_id)

    return {
        "message": "Excel válido y cargado correctamente",
        "file_id": file_id
    }
