text = input()
counts = {}

for char in text:
    counts[char] = counts.get(char, 0) + 1

print(max(counts, key=counts.get, default=""))
