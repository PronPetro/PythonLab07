import math

try:
    number = float(input("Введіть число: "))

    if number < 0:
        raise ValueError("Число не може бути від'ємним.")
    root = math.sqrt(number)

    print("Квадратний корінь з", number, "дорівнює", root)

except ValueError as e:
    print("Помилка:", e)

finally:
    print("Завершення процесу обчислення.")