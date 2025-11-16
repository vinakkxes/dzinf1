while True:
    input1 = input("Введите первое число или 'стоп' для выхода: ")
    
    if input1.lower() == "стоп":
        print("Выход из калькулятора")
        break
    
    operator = input("Введите оператор (+, -, *, /): ")
    
    input2 = input("Введите второе число: ")
    
    num1 = float(input1)
    num2 = float(input2)
        
    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            print("Ошибка: деление на ноль!")
            continue
        result = num1 / num2
    else:
        print("Ошибка: неверный оператор!")
        continue
        
    print(f"Результат: {num1} {operator} {num2} = {result}\n")
