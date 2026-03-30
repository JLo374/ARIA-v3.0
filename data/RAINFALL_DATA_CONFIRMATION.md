# 即時/歷史雨量資料確認報告

## 資料檢查結果摘要

### ✅ 已確認資料

#### 1. LIVE 模式：CWA O-A0002-001 API
- **來源**：中央氣象署氣象資料開放平台
- **資源ID**：O-A0002-001（自動雨量站）
- **格式**：JSON API 回應格式
- **狀態**：✅ 格式正確，與 simulation 模式相容

#### 2. SIMULATION 模式：fungwong_202511.json
- **檔案位置**：`data/scenarios/fungwong_202511.json`
- **站點數量**：1,256 個雨量站
- **時間戳記**：2025-11-11T18:50:00+08:00（所有站點一致）
- **地理覆蓋**：22 個縣市，346 個鄉鎮

#### 3. 資料完整性驗證
- **必要欄位**：✅ 所有站點包含完整欄位
  - StationName, StationId, ObsTime, GeoInfo, RainfallElement
- **地理資訊**：✅ 1,256/1,256 站點有座標資訊
- **雨量時段**：✅ 包含 6 個時段資料
  - Past10Min, Past1hr, Past3hr, Past6hr, Past12hr, Past24hr

#### 4. 關鍵站點驗證
- **蘇澳站 (C0UB10)**：✅ 找到並驗證
  - 1小時雨量：130.5mm（巔峰時刻）
  - 24小時雨量：421.0mm
  - 位置：宜蘭縣蘇澳鎮

- **東澳嶺站 (C1U840)**：最大24小時雨量
  - 24小時雨量：758.0mm
  - 位置：宜蘭縣南澳鄉

#### 5. 歷史資料來源
- **CoLife 歷史資料庫**：✅ 確認來源平台
- **原始格式**：CSV（約18萬行）
- **轉換格式**：JSON（CWA API 相容格式）
- **篩選條件**：2025/11/11 18:50 時刻快照

## 資料品質評估

### 優點 ✅
1. **格式一致性**：LIVE 和 SIMULATION 模式使用相同 JSON 結構
2. **資料完整性**：所有站點包含完整欄位和座標
3. **時間一致性**：所有站點時間戳記統一
4. **地理覆蓋**：涵蓋全台灣主要雨量站
5. **極值驗證**：關鍵站點數據符合預期（蘇澳 130.5mm/hr）

### 注意事項 ⚠️
1. **資料來源**：CoLife 原始資料約18萬行，已篩選為1,256站快照
2. **時間範圍**：SIMULATION 模式為單一時刻快照，非時間序列
3. **累積雨量**：南澳 1,062mm 為整場颱風多日累積（非單一快照值）

## 格式標準

### CWA O-A0002-001 API 標準格式
```json
{
  "success": "true",
  "result": {
    "resource_id": "O-A0002-001",
    "fields": []
  },
  "records": {
    "Station": [
      {
        "StationName": "站點名稱",
        "StationId": "站點ID",
        "ObsTime": {
          "DateTime": "ISO8601時間戳記"
        },
        "GeoInfo": {
          "CountyName": "縣市名稱",
          "TownName": "鄉鎮名稱", 
          "Coordinates": [
            {
              "StationLatitude": 緯度,
              "StationLongitude": 經度
            }
          ]
        },
        "RainfallElement": {
          "Past10Min": {"Precipitation": 10分鐘雨量},
          "Past1hr": {"Precipitation": 1小時雨量},
          "Past3hr": {"Precipitation": 3小時雨量},
          "Past6hr": {"Precipitation": 6小時雨量},
          "Past12hr": {"Precipitation": 12小時雨量},
          "Past24hr": {"Precipitation": 24小時雨量}
        }
      }
    ]
  }
}
```

## 結論

✅ **即時/歷史雨量資料已完全準備就緒**

1. **LIVE 模式**：可直接使用 CWA O-A0002-001 API
2. **SIMULATION 模式**：fungwong_202511.json 格式正確，資料完整
3. **資料一致性**：兩種模式使用相同的 JSON 結構
4. **關鍵驗證**：蘇澳站巔峰時刻 130.5mm/hr 已確認
5. **歷史來源**：CoLife 歷史資料庫轉換格式正確

所有雨量資料已準備完成，可直接用於 ARIA 系統的即時監測和歷史模擬功能。
