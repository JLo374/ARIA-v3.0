# 資料修正清單及執行計畫

## 資料檢查結果摘要

### ✅ 已確認資料
1. **W3 避難所 GeoDataFrame**
   - 來源：消防署避難收容處所資料（政府開放平台）
   - 檔案：`data/避難收容處所點位檔案v9.csv`
   - 狀態：資料完整，5,888 筆有效記錄
   - 問題：部分村里欄位為 NaN（可接受）

2. **W4 地形風險資料**
   - 來源：已存在的地形分析結果
   - 檔案：`terrain_risk_audit.json`
   - 狀態：包含 mean_elevation, max_slope
   - 問題：缺少 terrain_risk 欄位，風險等級不一致

3. **國土測繪中心鄉鎮市區界**
   - 來源：國土測繪中心
   - 檔案：`data/extracted_townships/TOWN_MOI_1140318.shp`
   - 狀態：資料完整，368 個鄉鎮市區
   - CRS：TWD97[2020] (EPSG:1026)

### ⚠️ 需要修正的資料
1. **河川距離分級資料**
   - 現有：只有 500m 緩衝區
   - 需要：新增 1000m 和 2000m 緩衝區
   - 來源：需要從 `data/riverpoly.shp` 重新生成

## 修正計畫

### Phase 1: 河川多級緩衝區生成
- [ ] 讀取原始河川資料 `data/riverpoly.shp`
- [ ] 確認 CRS 為 EPSG:3826
- [ ] 生成三級緩衝區：500m, 1000m, 2000m
- [ ] 儲存為獨立檔案供後續使用

### Phase 2: 地形風險資料整合
- [ ] 計算 terrain_risk 欄位（基於 mean_elevation 和 max_slope）
- [ ] 統一風險等級分類（High/Medium/Low/Safe）
- [ ] 與避難所資料整合

### Phase 3: 資料一致性檢查
- [ ] 確保所有資料使用相同 CRS (EPSG:3826)
- [ ] 驗證空間關係正確性
- [ ] 產出最終整合資料集

## 執行優先順序
1. **高優先級**：河川多級緩衝區生成（影響核心分析）
2. **中優先級**：地形風險資料整合
3. **低優先級**：資料一致性檢查和最終整合

## 預期輸出
- `data/river_buffers_500m.geojson`
- `data/river_buffers_1000m.geojson` 
- `data/river_buffers_2000m.geojson`
- 更新的 `terrain_risk_audit.json`
- 完整的避難所風險評估資料集
