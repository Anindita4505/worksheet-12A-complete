
import sys
from collections import Counter

filename = sys.argv[1]
position = int(sys.argv[2])

keyword = None

if len(sys.argv) > 3:
    keyword = sys.argv[3].lower()

with open(filename, "r", errors="replace") as file:
    lines = file.readlines()

counts = Counter()
skipped = 0

for line in lines:

    if keyword is not None and keyword not in line.lower():
        continue

    fields = line.split()

    if len(fields) <= position:
        skipped += 1
        continue

    key = fields[position]
    counts[key] += 1

print("Total lines:", len(lines))
print("\nTop 5:\n")

for key, count in counts.most_common(5):
    print(key, count)

print("\nSkipped", skipped, "lines that didn't fit the expected format")
