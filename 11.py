text = input().lower()
counts = {"vowels": 0, "consonants": 0}

for char in text:
    if char in "aeiou":
        counts["vowels"] += 1
    elif "a" <= char <= "z":
        counts["consonants"] += 1

print(counts)
