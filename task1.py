try:
    age = int(input("Введіть ваш вік: "))
    print("Ваш вік:", age)
    
except ValueError:
    print("Помилка: введене значення не є цілим числом.")