
import sys
from collections import Counter

filename = sys.argv[1]
position = int(sys.argv[2])

with open(filename, "r", errors="replace") as file:
    lines = file.readlines()

counts = Counter()

for line in lines:
    fields = line.split()

    if len(fields) > position:
        key = fields[position]
        counts[key] += 1

print("Total lines:", len(lines))
print("\nTop 5:\n")

for key, count in counts.most_common(5):
    print(key, count)
