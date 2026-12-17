import csv

daily_total = {}
daily_defects = {}

with open("data.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    print(reader.fieldnames)

    for row in reader:
        day = row["日期"]
        total = int(row["總產量"])
        defects = int(row["不良數"])

        if day not in daily_total:
            daily_total[day] = 0
            daily_defects[day] = 0

        daily_total[day] += total
        daily_defects[day] += defects

print("日期, 總產量, 總不良數, 不良率(%)")

week_total = 0
week_defects = 0

for day in sorted(daily_total):
    total = daily_total[day]
    defects = daily_defects[day]
    rate = defects / total * 100

    print(f"{day}, {total}, {defects}, {rate:.2f}%")

    week_total += total
    week_defects += defects

week_rate = week_defects / week_total * 100
print(f"本週總計：總產量 {week_total}, 總不良數 {week_defects}, 不良率 {week_rate:.2f}%")