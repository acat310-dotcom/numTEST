from fastapi import APIRouter, HTTPException, status
from typing import List
from app.models import NumberLogCreate, NumberLog, SummaryResponse, APIResponse
from app.services.supabase_service import supabase_service

router = APIRouter(prefix="/api", tags=["API"])

@router.post("/numbers", response_model=APIResponse)
async def add_number(payload: NumberLogCreate):
    """新增數值資料"""
    try:
        result = supabase_service.insert_number(payload.value)
        if not result["success"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=result["message"]
            )
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"伺服器錯誤: {str(e)}"
        )

@router.get("/numbers", response_model=List[NumberLog])
async def get_numbers(limit: int = 50):
    """取得資料列表"""
    try:
        return supabase_service.get_numbers(limit)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"讀取資料失敗: {str(e)}"
        )

@router.get("/summary", response_model=SummaryResponse)
async def get_summary():
    """取得統計摘要資訊"""
    try:
        return supabase_service.get_summary()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"取得摘要失敗: {str(e)}"
        )
