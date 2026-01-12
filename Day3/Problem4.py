# Problem 4: Merge Two Dictionaries

d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}

merged = {}

for k, v in d1.items():
    merged[k] = v

for k, v in d2.items():
    merged[k] = v

print(merged)
