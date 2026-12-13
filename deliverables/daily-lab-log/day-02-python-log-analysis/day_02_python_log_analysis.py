### Practice 01
import csv

rows = 0

with open('../data/security_events.csv', newline='', encoding='utf-8') as file:
    for row in csv.DictReader(file):
        rows += 1
    print(rows)
