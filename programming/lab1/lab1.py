x = float(input('введи x: '))
y = float(input('введи y: '))
R = float(input('введи R: '))

if ((-R <= x <= 0) and (0 <= y <= R) and (x ** 2 + y ** 2 <= R ** 2)) or \
        ((0 <= x <= R) and (-R <= y <= 0) and (x ** 2 + y ** 2 <= R **2)):
    if (x * x + y * y == R * R) or (x == -R) or (x == R) or (y == -R) or (y == R):
        print('Точка лежит на границе')
    else:
        print('Точка лежит в серой зоне')
else:
    print('точка не попадает в серую область')
# Проверка завершена
