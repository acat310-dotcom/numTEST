# 📊 專業版數值監控系統 (Number Monitor System)

這是一個生產環境導向的數值監控 Web App，使用 **FastAPI** 作為後端，**Supabase** 作為 PostgreSQL 資料庫，支援 **Render** 雲端部署。

## ✨ 功能亮點
- **即時數據紀錄**：簡易的前台輸入介面，自動判斷數據安全性。
- **動態管理後台**：每 5 秒自動更新資料，包含多維度統計摘要卡片。
- **危險值預警**：當數值 `≥ 55` 時，系統自動標記為 **危險** 並高亮顯示。
- **具備生產標準的架構**：模組化程式碼、Pydantic 資料驗證、完善的日誌紀錄。

## 🛠️ 技術棧
- **後端**: Python 3.11, FastAPI, Uvicorn
- **資料庫**: Supabase (PostgreSQL)
- **前端**: Jinja2, HTML5, CSS3 (Vanilla), JavaScript (ES6+)
- **部署**: Render

## 📁 專案結構
```text
project/
├── app/
│   ├── main.py          # 應用程式進入點與配置
│   ├── config.py        # 環境變數與常數管理
│   ├── models.py        # Pydantic 資料結構定義
│   ├── routes/          # 路由模組 (API 與 Web)
│   ├── services/        # 業務邏輯與資料庫互動 (Supabase)
│   ├── static/          # 靜態 CSS 樣式
│   └── templates/       # Jinja2 網頁模板
├── .env.example         # 環境變數範例
├── README.md            # 專案說明文件
├── render.yaml          # Render Blueprint 部署檔
├── requirements.txt     # Python 依賴
└── supabase_schema.sql  # 資料表建置 SQL
```

## 🚀 快速開始

### 1. Supabase 初始化
1. 前往 [Supabase](https://supabase.com/) 建立新專案。
2. 在 SQL Editor 中貼上 `supabase_schema.sql` 的內容並執行。
3. 在專案設定中取得 `SUPABASE_URL` 與 `SUPABASE_KEY` (anon key)。

### 2. 本地開發設定
1. 複製 `.env.example` 並重新命名為 `.env`。
2. 填入您的 Supabase 資訊。
3. 安裝依賴：
   ```bash
   pip install -r requirements.txt
   ```
4. 啟動應用程式：
   ```bash
   python -m app.main
   ```
5. 訪問 `http://localhost:8000`。

### 3. 部署到 Render
1. 將專案推送到 GitHub。
2. 在 Render Dashboard 中選擇 **New > Blueprint Instance**。
3. 連結您的倉庫，Render 會自動根據 `render.yaml` 進行部署。
4. **重要**：請在 Render 的環境變數設定中手動加入 `SUPABASE_URL` 與 `SUPABASE_KEY`。

## 📡 API 說明
- `POST /api/numbers`: 新增一筆數值 (JSON: `{"value": 10}`)。
- `GET /api/numbers`: 取得最新 50 筆紀錄。
- `GET /api/summary`: 取得統計摘要 (總筆數、危險筆數、最新動態)。

## 📝 擴充建議
- **登入機制**: 可整合 Supabase Auth 提供受保護的管理後台。
- **圖表分析**: 引入 Chart.js 將數值趨勢可視化。
- **通知通知**: 當觸發危險值時，透過服務層發送 Discord 或 Line 通知。
