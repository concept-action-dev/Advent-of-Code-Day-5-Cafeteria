with open("input.txt", "r") as file:
    lines = [line.strip() for line in file]

# ================================
# SPLIT INTO RANGES AND IDS
# ================================

ranges = []
ids = []

section = "ranges"

for line in lines:
    if line == "":
        section = "ids"
        continue

    if section == "ranges":
        start, end = line.split("-")
        ranges.append((int(start), int(end)))
    else:
        ids.append(int(line))

# ================================
# COUNT FRESH INGREDIENTS
# ================================

fresh_count = 0

for ingredient_id in ids:
    is_fresh = False

    for start, end in ranges:
        if start <= ingredient_id <= end:
            is_fresh = True
            break

    if is_fresh:
        fresh_count += 1

# ================================
# FINAL ANSWER
# ================================

print("Number of fresh ingredient IDs:", fresh_count)
