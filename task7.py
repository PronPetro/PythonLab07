class InvalidOperationError(Exception):
    """Власний виняток для некоректної арифметичної операції."""
    pass


while True:
    try:
        num1 = float(input("Введіть перше число: "))
    except ValueError:
        print("Помилка: перше значення має бути числом.\n")
        continue

    try:
        num2 = float(input("Введіть друге число: "))
    except ValueError:
        print("Помилка: друге значення має бути числом.\n")
        continue

    operation = input("Виберіть операцію (+, -, *, /): ").strip()

    try:
        if operation not in ("+", "-", "*", "/"):
            raise InvalidOperationError("Некоректна операція. Використовуйте лише +, -, *, /.")

        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            result = num1 / num2

        print("Результат:", num1, operation, num2, "=", result)

    except ZeroDivisionError:
        print("Помилка: ділення на нуль неможливе.")
    except InvalidOperationError as e:
        print("Помилка:", e)

    repeat = input("Бажаєте виконати ще одну операцію? (так/ні): ").strip().lower()
    if repeat not in ("так", "yes", "y", "т", "+"):
        print("Програму завершено. До зустрічі!")
        break
    print()