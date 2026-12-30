x = float(input('введи x: '))
y = float(input('введи y: '))
result = ''

if -2 <= x <= 0 and 0 <= y <= 2 and x ** 2 + (y - 1) ** 2 >= 1:
    result = 'M1'
elif x ** 2 + (y - 1) ** 2 <= 1 and (x + 1) ** 2 + y ** 2 <= 1 and  x ** 2 + y ** 2 >= 1:
    result = 'M2'
elif (x - 1) ** 2 + y ** 2 <= 1 and x ** 2 + y ** 2 <= 1 and x ** 2 + (y - 1) ** 2 >= 1 \
        and x ** 2 + (y + 1) ** 2 >= 1  and 2 <= x <= 0 and 1 <= y <= -1:
    result = 'M3'
elif (x + 1) ** 2 + x ** 2 >= 1 and -2 <= x <= -1 and -1 <= y <= 0:
    result = 'M4'
elif x ** 2 + (y + 1) ** 2 <= 1 and x ** 2 + y ** 2 >= 1 and (x + 1) ** 2 + y ** 2 >= 1 and -1 <= x <= 0 and -2 <= y <= -1:
    result = 'M5'
else:
    result = 'не попадает ни в одну из выделенных областей'
print('Точка с координатами (', x,';', y,') находится в облости:', result)
# Проверка завершена
