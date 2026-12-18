from ast import literal_eval

data = literal_eval(input())
inverted = {}

for key, value in data.items():
    inverted[value] = key

print(inverted)
