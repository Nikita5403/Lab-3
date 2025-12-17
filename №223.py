print("Вхідні дані:")
numbers = []
while True:
    x = int(input())
    if x > 100:
        break
    numbers.append(x)
print("Вихідні дані:")
for x in numbers:
    if x >= 10:
        print(x)