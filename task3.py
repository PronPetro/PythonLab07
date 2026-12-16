try:
    number = int(input("Введіть ціле число: "))

except ValueError:
    print("Помилка: введено не ціле число.")
    
else:
    if number % 2 == 0:
        print("Число", number, "є парним.")
    else:
        print("Число", number, "є непарним.")