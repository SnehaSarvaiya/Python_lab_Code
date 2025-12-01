import csv

filename = "Book1.csv"   # your CSV file

odd_count = 0

with open(filename, "r", newline="") as f:
    reader = csv.reader(f)          # read rows from CSV [web:114][web:117]
    for row in reader:
        if not row:                 # skip empty rows
            continue
        n = int(row[0])             # first (and only) column
        if n % 2 != 0:              # odd check
            odd_count += 1

print("Number of odd integers:", odd_count)
