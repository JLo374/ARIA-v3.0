#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
資料修正腳本：修正河川多級緩衝區和地形風險資料
"""

import os
import geopandas as gpd
import pandas as pd
import numpy as np
from pathlib import Path

def setup_paths():
    """設定路徑"""
    base_path = Path(__file__).parent
    data_path = base_path
    
    return {
        'river_shp': data_path / 'riverpoly.shp',
        'shelters_csv': data_path / '避難收容處所點位檔案v9.csv',
        'townships_shp': data_path / 'extracted_townships' / 'TOWN_MOI_1140318.shp',
        'terrain_risk_json': base_path.parent / 'terrain_risk_audit.json',
        'outputs': {
            'buffer_500m': data_path / 'river_buffers_500m.geojson',
            'buffer_1000m': data_path / 'river_buffers_1000m.geojson',
            'buffer_2000m': data_path / 'river_buffers_2000m.geojson',
            'terrain_risk_fixed': base_path.parent / 'terrain_risk_audit_fixed.json'
        }
    }

def load_river_data(paths):
    """載入河川資料"""
    print("=== 載入河川資料 ===")
    
    if not paths['river_shp'].exists():
        raise FileNotFoundError(f"找不到河川資料檔案: {paths['river_shp']}")
    
    rivers = gpd.read_file(paths['river_shp'])
    print(f"✓ 載入 {len(rivers)} 個河川特徵")
    print(f"✓ 原始 CRS: {rivers.crs}")
    
    # 確保使用 EPSG:3826
    if str(rivers.crs) != 'EPSG:3826':
        print("轉換坐標系統至 EPSG:3826...")
        rivers = rivers.to_crs(epsg=3826)
        print(f"✓ 轉換後 CRS: {rivers.crs}")
    
    return rivers

def create_multi_level_buffers(rivers, paths):
    """建立多級緩衝區"""
    print("\n=== 建立多級緩衝區 ===")
    
    buffer_distances = [500, 1000, 2000]
    buffer_files = [
        paths['outputs']['buffer_500m'],
        paths['outputs']['buffer_1000m'], 
        paths['outputs']['buffer_2000m']
    ]
    
    for distance, output_file in zip(buffer_distances, buffer_files):
        print(f"建立 {distance}m 緩衝區...")
        
        # 建立緩衝區
        buffer = rivers.buffer(distance)
        
        # 建立 GeoDataFrame
        buffer_gdf = gpd.GeoDataFrame(
            geometry=buffer,
            crs='EPSG:3826'
        )
        
        # 移除空幾何
        buffer_gdf = buffer_gdf[~buffer_gdf.is_empty]
        
        # 儲存
        buffer_gdf.to_file(output_file, driver='GeoJSON')
        
        print(f"✓ 儲存 {len(buffer_gdf)} 個緩衝區特徵至 {output_file}")
        print(f"✓ 總面積: {buffer.area.sum():,.0f} m²")

def fix_terrain_risk_data(paths):
    """修正地形風險資料"""
    print("\n=== 修正地形風險資料 ===")
    
    if not paths['terrain_risk_json'].exists():
        print("⚠️  找不到地形風險資料檔案，跳過修正")
        return
    
    # 載入現有資料
    with open(paths['terrain_risk_json'], 'r', encoding='utf-8') as f:
        terrain_data = pd.read_json(f)
    
    print(f"✓ 載入 {len(terrain_data)} 筆地形風險記錄")
    
    # 計算 terrain_risk 分數 (0-100)
    def calculate_terrain_risk(row):
        """基於高程和坡度計算地形風險分數"""
        elevation = row.get('mean_elevation', 0)
        slope = row.get('max_slope', 0)
        
        # 標準化高程風險 (0-50分)
        elevation_risk = min(elevation / 10, 50)  # 每10m加1分，最高50分
        
        # 標準化坡度風險 (0-50分)  
        slope_risk = min(slope / 2, 50)  # 每2度加1分，最高50分
        
        return elevation_risk + slope_risk
    
    # 統一風險等級
    def standardize_risk_level(risk_score):
        """標準化風險等級"""
        if risk_score >= 75:
            return 'High'
        elif risk_score >= 50:
            return 'Medium' 
        elif risk_score >= 25:
            return 'Low'
        else:
            return 'Safe'
    
    # 新增 terrain_risk 欄位
    terrain_data['terrain_risk'] = terrain_data.apply(calculate_terrain_risk, axis=1)
    
    # 修正風險等級
    terrain_data['risk_level'] = terrain_data['terrain_risk'].apply(standardize_risk_level)
    
    # 統計結果
    risk_counts = terrain_data['risk_level'].value_counts()
    print("✓ 風險等級分布:")
    for level, count in risk_counts.items():
        print(f"  {level}: {count} 個避難所")
    
    # 儲存修正後的資料
    terrain_data.to_json(paths['outputs']['terrain_risk_fixed'], 
                        orient='records', 
                        force_ascii=False, 
                        indent=2)
    
    print(f"✓ 儲存修正後的資料至 {paths['outputs']['terrain_risk_fixed']}")

def main():
    """主執行函數"""
    print("🔧 開始執行資料修正...")
    
    # 設定路徑
    paths = setup_paths()
    
    try:
        # 1. 載入河川資料
        rivers = load_river_data(paths)
        
        # 2. 建立多級緩衝區
        create_multi_level_buffers(rivers, paths)
        
        # 3. 修正地形風險資料
        fix_terrain_risk_data(paths)
        
        print("\n✅ 資料修正完成！")
        print("\n產出檔案:")
        for name, path in paths['outputs'].items():
            if path.exists():
                print(f"  ✓ {name}: {path}")
        
    except Exception as e:
        print(f"❌ 執行失敗: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = main()
    exit(exit_code)
