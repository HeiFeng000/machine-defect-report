![每日不良率趨勢](daily_rate_chart.png)
作品名稱：機台不良率每日／每週統計與圖表（模擬練習作品）
作者：黑風｜Python自動化
完成日期：2026/12/17

【作品背景】
靈感來自真實接案需求：10 種機種、約 12 台機台、24 小時運作，需記錄每日與每週不良頻率並轉成圖表。
本作品使用「模擬資料」進行練習，非真實工廠資料。

【檔案說明】
1. machine_report.py：產生模擬資料，輸出 data.csv（12 台機台 × 7 天 = 84 筆）
2. data.csv：原始模擬資料（日期、機種、機台、總產量、不良數）
3. analyze_report.py：計算每日總產量、總不良數、不良率，以及本週總計
4. worst_machines.py：統計每台機台不良率，排出最差前 3 名
5. export_summary.py：將每日統計結果輸出成 daily_summary.csv
6. daily_summary.csv：每日統計報表（可直接給客戶打開）
7. daily_summary_chart.xlsx：Excel 報表與「每日不良率趨勢」折線圖
8. worst_machines.csv:最差機台前3名排行

【執行順序】
先執行 machine_report.py 產生 data.csv，
再執行 analyze_report.py、worst_machines.py、export_summary.py，
最後用 Excel 開啟 daily_summary_chart.xlsx 查看圖表。

【本作品展示技能】
- Python 基礎語法、CSV 檔案讀寫、迴圈與字典統計
- 資料清理與欄位比對（KeyError 除錯）
- 每日／每週分組統計與不良率計算
- 找出異常機台排行
- Excel 匯入 UTF-8 CSV、另存 xlsx、折線圖製作
- 使用 AI 輔助開發、除錯與文件整理

【備註】
本作品為學習與作品集展示用途，資料為隨機模擬。