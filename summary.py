
import sys

filename = sys.argv[1]
position = int(sys.argv[2])

keyword = None

if len(sys.argv) > 3:
    keyword = sys.argv[3].lower()

with open(filename, "r", errors="replace") as file:
    lines = file.readlines()

counts = {}
skipped = 0

for line in lines:

    if keyword is not None and keyword not in line.lower():
        continue

    fields = line.split()

    if len(fields) <= position:
        skipped += 1
        continue

    key = fields[position]

    if key in counts:
        counts[key] += 1
    else:
        counts[key] = 1

print("Total lines:", len(lines))
print("\nTop 5:\n")

for i in range(5):

    if not counts:
        break

    best_key = ""
    best_count = -1

    for key in counts:
        if counts[key] > best_count:
            best_key = key
            best_count = counts[key]

    print(best_key, best_count)

    del counts[best_key]

print("\nSkipped", skipped, "lines that didn't fit the expected format")
