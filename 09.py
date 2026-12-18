words = input().split()
groups = {}

for word in words:
    letter = word[0]
    if letter not in groups:
        groups[letter] = []
    groups[letter].append(word)

print(groups)
