h = float(input('введите h: '))
a = 0.1
b = 2.2
k = int((b - a) / h) + 1
x = a
for i in range(k):
    if x > b + 0.01:
        break
    y = x ** 2 - math.cos(x + 1) ** 2
    print('x = ', round(x, 2), 'y = ', round(y, 2))
    x += h
# Проверка завершена
