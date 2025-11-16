import random

secret_number = random.randint(1, 100)
attempts = 0
guessed = False

while not guessed:
    guess = int(input("Введите вашу догадку: "))
    attempts += 1
        
    if guess < secret_number:
        print("Загаданное число БОЛЬШЕ")
    elif guess > secret_number:
        print("Загаданное число МЕНЬШЕ")
    else:
        print(f"Вы угадали число {secret_number}!")
        print(f"Количество попыток: {attempts}")
        guessed = True
