def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Ошибка: деление на ноль!"

def power(a, b):
    return a ** b

def mod(a, b):
    if b != 0:
        return a % b
    else:
        return "Ошибка: деление на ноль!"

operations = {
    "1": add,
    "2": subtract,
    "3": multiply,
    "4": divide,
    "5": power,
    "6": mod
}

print("Калькулятор на Python")
print("Доступные операции:")
print("1. Сложение (+)")
print("2. Вычитание (-)")
print("3. Умножение (*)")
print("4. Деление (/)")
print("5. Возведение в степень (**)")
print("6. Остаток от деления (%)")

while True:
    try:
        num1 = float(input("Введите первое число: "))
        num2 = float(input("Введите второе число: "))

        operation = input("Выберите операцию (1/2/3/4/5/6) или 'q' для выхода: ")

        if operation == "q":
            print("Выход из программы.")
            break

        if operation in operations:
            result = operations[operation](num1, num2)
            print(f"Результат: {result}")
        else:
            print("Ошибка: некорректная операция.")

    except ValueError:
        print("Ошибка: введите корректные числа!")
