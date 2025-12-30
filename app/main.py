import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

from fastapi import FastAPI
from app.routers import (
    excel_upload,
    excel_download,
    excel_reader,
    excel_template
)

app = FastAPI(title="Excel Patient API")

app.include_router(excel_upload.router)
app.include_router(excel_download.router)
app.include_router(excel_reader.router)
app.include_router(excel_template.router)
