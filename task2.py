N = int(input("Введите число N: "))
print(f"Простые числа в диапазоне от 2 до {N}:")

for num in range(2, N + 1):
    is_prime = True
    
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    
    if is_prime:
        print(num, end=" ")
