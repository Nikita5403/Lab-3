print("Вхідні дані:")
numbers = []
try:
    while True:
        numbers.append(input())
except EOFError:
    pass

print("Вихідні дані:")
for n in numbers:
    n = n.strip()
    if n == "":
        continue
    s = sum(int(d) for d in n if d.isdigit())
    print(s)
