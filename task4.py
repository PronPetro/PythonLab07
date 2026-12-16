try:
    number = float(input("Введіть число: "))
    cube = number ** 3

except ValueError:
    print("Помилка: введено некоректне число.")

else:
    print("Куб числа", number, "дорівнює", cube)