from fastapi import APIRouter
from app.services.excel_service import read_and_validate_excel

router = APIRouter(prefix="/excel", tags=["Excel"])

@router.get("/to-json/{file_id}")
def excel_to_json(file_id: str):
    df = read_and_validate_excel(file_id)
    return df.to_dict(orient="records")
