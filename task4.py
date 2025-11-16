initial_deposit = float(input("Введите начальную сумму вклада: "))
annual_rate = float(input("Введите годовую процентную ставку (%): "))
target_amount = float(input("Введите желаемую конечную сумму: "))

current_amount = initial_deposit
years = 0

while current_amount < target_amount:
    years += 1
    current_amount = current_amount * (1 + annual_rate / 100)
    
    if years % 5 == 0 or current_amount >= target_amount:
        print(f"Через {years} лет: {current_amount:.2f} руб.")

print(f"\nПотребуется лет: {years}")
print(f"Итоговая сумма: {current_amount:.2f} руб.")
