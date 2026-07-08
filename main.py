from analyzer.reader import read_csv
from analyzer.summary import get_summary
from analyzer.validator import count_missing, count_duplicates ,Reread
from analyzer.statistics import column_stats

lines = read_csv("data/sales_data.csv")

rows, cols, headers = get_summary(lines)

print(f"Rows : {rows}")
print(f"Columns : {cols}")

print("\nHeaders")
for i, h in enumerate(headers, start=1):
    print(f"{i}. {h}")

print(f"\nMissing Values : {count_missing(lines)}")
print(f"Duplicate Rows : {count_duplicates(lines)}")

stats = column_stats(lines, 1)

print("\nStatistics")
print(stats)



Region = Reread(lines, "Asia")

if Region:
    print(Region)
    
else:
    print("Region not found")