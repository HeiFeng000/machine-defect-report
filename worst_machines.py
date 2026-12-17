import csv

machine_total = {}
machine_defects = {}

with open("data.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        machine = row["機台"]
        total = int(row["總產量"])
        defects = int(row["不良數"])

        if machine not in machine_total:
            machine_total[machine] = 0
            machine_defects[machine] = 0

        machine_total[machine] += total
        machine_defects[machine] += defects

results = []

for machine in machine_total:
    total = machine_total[machine]
    defects = machine_defects[machine]
    rate = defects / total * 100
    results.append((machine, total, defects, rate))

# 依不良率由高到低排序
results.sort(key=lambda x: x[3], reverse=True)

print("機台, 總產量, 總不良數, 不良率(%)")

# 先印出最慘的前 3 台
for machine, total, defects, rate in results[:3]:
    print(f"{machine}, {total}, {defects}, {rate:.2f}%")
import csv

machine_total = {}
machine_defects = {}

with open("data.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        machine = row["機台"]
        total = int(row["總產量"])
        defects = int(row["不良數"])

        if machine not in machine_total:
            machine_total[machine] = 0
            machine_defects[machine] = 0

        machine_total[machine] += total
        machine_defects[machine] += defects

results = []

for machine in machine_total:
    total = machine_total[machine]
    defects = machine_defects[machine]
    rate = defects / total * 100
    results.append((machine, total, defects, rate))

results.sort(key=lambda x: x[3], reverse=True)

# 輸出成 CSV：最差前 3 名
with open("worst_machines.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["機台", "總產量", "總不良數", "不良率(%)"])

    for machine, total, defects, rate in results[:3]:
        writer.writerow([machine, total, defects, f"{rate:.2f}"])

print("worst_machines.csv 生成成功！")