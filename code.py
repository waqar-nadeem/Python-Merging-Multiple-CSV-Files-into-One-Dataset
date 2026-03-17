import csv
import glob

files = glob.glob("*.csv")

rows = []
header = None

for file in files:
    with open(file, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        h = next(reader)
        if header is None:
            header = h
        for r in reader:
            rows.append(r)

with open("merged.csv", "w", newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(rows)
