cities = ["New York", "New York", "Chicago", "New York", "Phoenix"]

counts = {}
for city in cities:
    if city in counts:
        counts[city] = counts[city] + 1
    else:
        counts[city] = 1

print(counts)