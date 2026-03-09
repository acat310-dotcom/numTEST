-- ==========================================
-- 數值監控系統 - Supabase 資料表建置腳本
-- ==========================================

-- 1. 建立資料表
CREATE TABLE number_logs (
    id BIGINT PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
    value INTEGER NOT NULL,
    status TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 2. 啟動資料列層級安全 (Row Level Security)
ALTER TABLE number_logs ENABLE ROW LEVEL SECURITY;

-- 3. 建立 Policy (允許所有人讀取與新增)
-- 注意：在正式生產環境中，請根據需求限制權限
CREATE POLICY "允許公開匿名新增" ON number_logs 
FOR INSERT WITH CHECK (true);

CREATE POLICY "允許公開匿名查詢" ON number_logs 
FOR SELECT USING (true);

-- 4. 建立索引以優化查詢效能
CREATE INDEX idx_number_logs_created_at ON number_logs (created_at DESC);
