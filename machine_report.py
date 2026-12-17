import csv
import random

# 10 種機種
models = [f"機種{i}" for i in range(1, 11)]

# 12 台機台
machines = [f"機台{i:02d}" for i in range(1, 13)]

# 7 天模擬日期（12/11 ~ 12/17）
days = [f"2026-12-{d:02d}" for d in range(11, 18)]

with open("data.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)

    # 標題列
    writer.writerow(["日期", "機種", "機台", "總產量", "不良數"])

    for day in days:
        for machine in machines:
            model = random.choice(models)
            total = random.randint(800, 1200)
            defects = random.randint(0, 67)
            writer.writerow([day, model, machine, total, defects])

print("data.csv 生成成功！")