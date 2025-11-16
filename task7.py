numbers = []
previous_number = None

while True:
    number = float(input("Введите число: "))
    numbers.append(number)
        
    if (previous_number is not None and number == previous_number) or sum(numbers) > 100:
        break
        
    previous_number = number

total_sum = sum(numbers)
count = len(numbers)

print(f"Количество введенных чисел: {count}")
print(f"Сумма всех чисел: {total_sum}")
print(f"Все введенные числа: {numbers}")
