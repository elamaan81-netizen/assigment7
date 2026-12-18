def count_chars(word):
    counts = {}
    for char in word:
        counts[char] = counts.get(char, 0) + 1
    return counts


first, second = input().split()

if count_chars(first) == count_chars(second):
    print("Anagram")
else:
    print("Not Anagram")
