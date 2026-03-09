import logging
from supabase import create_client, Client
from app.config import Config

# 設定日誌
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SupabaseService:
    """封裝所有與 Supabase PostgreSQL 互動的邏輯"""
    
    def __init__(self):
        try:
            self.supabase: Client = create_client(Config.SUPABASE_URL, Config.SUPABASE_KEY)
            logger.info("Supabase 客戶端初始化完成")
        except Exception as e:
            logger.error(f"Supabase 初始化失敗: {e}")
            self.supabase = None

    def insert_number(self, value: int):
        """判斷狀態並插入新數值紀錄"""
        if not self.supabase:
            return {"success": False, "message": "資料庫連線未建立"}
            
        status = "danger" if value >= Config.DANGER_THRESHOLD else "normal"
        data = {
            "value": value,
            "status": status
        }
        
        try:
            response = self.supabase.table("number_logs").insert(data).execute()
            if response.data:
                return {
                    "success": True, 
                    "message": f"資料儲存成功 {'(此筆為危險值)' if status == 'danger' else ''}",
                    "data": response.data[0]
                }
            return {"success": False, "message": "插入資料後未收到回傳結果"}
        except Exception as e:
            logger.error(f"插入資料失敗: {e}")
            return {"success": False, "message": f"資料庫寫入錯誤: {str(e)}"}

    def get_numbers(self, limit: int = 50):
        """讀取最新資料列表"""
        if not self.supabase:
            return []
        try:
            response = self.supabase.table("number_logs")\
                .select("*")\
                .order("created_at", desc=True)\
                .limit(limit)\
                .execute()
            return response.data or []
        except Exception as e:
            logger.error(f"讀取資料失敗: {e}")
            return []

    def get_summary(self):
        """計算統計摘要資訊"""
        if not self.supabase:
            return {"total_count": 0, "danger_count": 0}
            
        try:
            # 取得總筆數與危險筆數 (在 Supabase RLS 允許下可直接運算或讀取全表)
            # 這裡為了展示邏輯，我們先讀取最近 100 筆來做簡易統計，生產環境建議使用 RPC 或專門的 count API
            response = self.supabase.table("number_logs").select("*").order("created_at", desc=True).execute()
            all_data = response.data or []
            
            total = len(all_data)
            danger = sum(1 for item in all_data if item['status'] == 'danger')
            
            latest = all_data[0] if all_data else None
            
            return {
                "total_count": total,
                "danger_count": danger,
                "latest_value": latest['value'] if latest else None,
                "latest_status": latest['status'] if latest else None
            }
        except Exception as e:
            logger.error(f"取得摘要失敗: {e}")
            return {"total_count": 0, "danger_count": 0}

# 單例模式供其他模組使用
supabase_service = SupabaseService()
