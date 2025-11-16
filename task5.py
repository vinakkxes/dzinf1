print("Программа запрашивает положительное целое число")

while True:
    user_input = input("Введите положительное целое число: ")
    
    number = int(user_input)
        
    if number > 0:
        print(f"✓ Отлично! Вы ввели корректное число: {number}")
        break
    else:
        print("✗ Ошибка: число должно быть положительным (больше 0)")
