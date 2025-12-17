print("Вхідні дані:")
prev = int(input())
count = 0
while True:
    x = int(input())
    if x == 0:
        break
    if x > prev:
        count += 1
    prev = x
print("\nВихідні дані:")
print(count)
