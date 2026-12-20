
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

top_five = []
remaining = counts.copy()

for i in range(5):

    if not remaining:
        break

    best_key = ""
    best_count = -1

    for key in remaining:
        if remaining[key] > best_count:
            best_key = key
            best_count = remaining[key]

    top_five.append((best_key, best_count))
    del remaining[best_key]

print("\nTop 5:\n")

for key, count in top_five:
    print(key, count)

print("\nTop 5 bar chart:\n")

if top_five:
    max_count = top_five[0][1]

    for key, count in top_five:
        bar_length = int(count / max_count * 50)
        bar = "#" * bar_length
        print(key, bar, count)

print("\nSkipped", skipped, "lines that didn't fit the expected format")
