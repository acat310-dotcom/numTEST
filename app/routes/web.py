from fastapi import APIRouter, Request, status
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

router = APIRouter(tags=["Web"])
templates = Jinja2Templates(directory="app/templates")

@router.get("/", response_class=HTMLResponse)
async def index_page(request: Request):
    """首頁輸入頁面"""
    return templates.TemplateResponse(
        "index.html", 
        {"request": request, "page_title": "數值監控系統 - 資料輸入"}
    )

@router.get("/admin", response_class=HTMLResponse)
async def admin_page(request: Request):
    """後台管理頁面"""
    return templates.TemplateResponse(
        "admin.html", 
        {"request": request, "page_title": "數值監控系統 - 管理後台"}
    )
