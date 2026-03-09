import os
from dotenv import load_dotenv

# 載入 .env 檔案
load_dotenv()

class Config:
    """集中管理專案配置與環境變數"""
    SUPABASE_URL: str = os.getenv("SUPABASE_URL", "")
    SUPABASE_KEY: str = os.getenv("SUPABASE_KEY", "")
    APP_ENV: str = os.getenv("APP_ENV", "development")
    
    # 業務邏輯常數
    DANGER_THRESHOLD: int = 55
    
    @classmethod
    def validate(cls):
        """驗證必要環境變數是否存在"""
        missing = []
        if not cls.SUPABASE_URL or "your_supabase_url" in cls.SUPABASE_URL:
            missing.append("SUPABASE_URL")
        if not cls.SUPABASE_KEY or "your_supabase_key" in cls.SUPABASE_KEY:
            missing.append("SUPABASE_KEY")
        
        if missing:
            raise ValueError(f"缺少必要環境變數: {', '.join(missing)}。請參考 .env.example 並設定正確的值。")

# 立即驗證配置 (在導入時檢查)
# Config.validate() # 在本地開發時可以視需求開啟
