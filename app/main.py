import logging
import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routes import api, web
from app.config import Config

# 設定日誌
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def create_app() -> FastAPI:
    app = FastAPI(
        title="專業版數值監控系統",
        description="基於 FastAPI + Supabase + Render 的即時監控 Web App",
        version="1.0.0"
    )

    # 掛載靜態檔案與模板 (確保路徑正確)
    app.mount("/static", StaticFiles(directory="app/static"), name="static")

    # 註冊路由
    app.include_router(web.router)
    app.include_router(api.router)

    @app.on_event("startup")
    async def startup_event():
        logger.info(f"應用程式正在啟動，目前環境: {Config.APP_ENV}")
        # 這裡可以加入配置驗證

    return app

app = create_app()

if __name__ == "__main__":
    # 用於本地直接執行 python app/main.py
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
