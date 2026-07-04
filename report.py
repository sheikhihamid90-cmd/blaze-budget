import csv
from collections import defaultdict

source = 'data.csv'
target = 'summary.txt'
totals = defaultdict(int)

with open(source, newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        totals[row['category']] += int(row['amount'])

lines = ['Blaze Budget Summary', '====================', '']
for category, amount in sorted(totals.items()):
    lines.append(f'{category}: {amount}')

with open(target, 'w', encoding='utf-8') as file:
    file.write('\n'.join(lines))

print('Summary generated in summary.txt')
