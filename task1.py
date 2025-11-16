numbers_input = input("Введите числа через пробел: ")
numbers = [float(num) for num in numbers_input.split()]
sum_result = 0
product_result = 1

for num in numbers:
    sum_result += num


for num in numbers:
    product_result *= num

print(f"Сумма всех чисел: {sum_result}")
print(f"Произведение всех чисел: {product_result}")
