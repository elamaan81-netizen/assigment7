import sys

scores = {}

for line in sys.stdin:
    if not line.strip():
        break
    name, score = line.split()
    scores[name] = int(score)

print(scores)
for name, score in scores.items():
    result = "Pass" if score >= 60 else "Fail"
    print(f"{name}: {result}")
