n = int(input())
data = {}

for _ in range(n):
    parts = input().split(maxsplit=1)
    key = parts[0]
    value = parts[1] if len(parts) == 2 else ""
    if value.upper() == "NONE":
        value = None
    data[key] = value

print(data)

cleaned = {}
for key, value in data.items():
    if value is not None and value != "":
        cleaned[key] = value

print(cleaned)
