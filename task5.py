try:
    text = input("Введіть рядок: ")

    if len(text) == 0:
        raise ValueError("Рядок порожній.")
    
    print("Довжина рядка:", len(text))
    
except ValueError:
    print("Помилка: ви не ввели жодного символу.")