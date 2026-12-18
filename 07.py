from ast import literal_eval

left, right = input().split("}", 1)
first = literal_eval(left + "}")
second = literal_eval(right.strip())

first.update(second)
print(first)
