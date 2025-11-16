numbers = []

while True:
    number = float(input("Введите число: "))
        
    if number == 0:
        break
        
    if number < 0:
        print("Отрицательное число игнорируется")
        continue
        
    numbers.append(number)


if numbers:
    max_number = max(numbers)
    min_number = min(numbers)
    print(f"\nМаксимальное число: {max_number}")
    print(f"Минимальное число: {min_number}")
    print(f"Всего положительных чисел: {len(numbers)}")
else:
    print("\nНе было введено ни одного положительного числа")
