try:
    num1 = float(input("Введіть перше число: "))
    num2 = float(input("Введіть друге число: "))

    total = num1 + num2

except ValueError:
    print("Помилка: обидва значення мають бути числами.")
    
else:
    print("Сума чисел:", total)