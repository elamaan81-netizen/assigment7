n = int(input())
scores = {}

for _ in range(n):
    subject, score = input().split()
    scores[subject] = int(score)

print(scores)
if scores:
    print(max(scores, key=scores.get))
