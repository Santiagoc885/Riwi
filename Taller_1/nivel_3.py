# Nivel 3 — Bucles y Repetición
# Objetivo: Dominar for y while, control de iteraciones y sumatorias.

# Contar del 1 al 10.
# Sumatoria del 1 al n. 
# Tabla de multiplicar.
# Contador regresivo con while.
# Adivina el número (usar random).
# Sumar hasta que el usuario escriba 0.


def count():  
    n = int(input("Enter the number you want to count to: "))
    for i in range(n):
        print(i + 1)



def summation():
    n = int(input("ingresa numero para detener la secuencia: "))
    sum = 0    
    for i  in range(n+1): 
        print(f"Este es el numero a contar: {i}")
        sum += i 
        print(sum)


def table():
    n = int(input("Enter the number to see its multiplication table: "))
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")


def countdown():
    n = int(input("Enter the number to start the countdown: "))
    while n >= 0:
        print(n)
        n -= 1


import random
def guess_number():
    number_to_guess = random.randint(1, 50)
    guess = None
    while guess != number_to_guess:
        guess = int(input("Guess the number between 1 and 50: "))
        if guess < number_to_guess:
            print("Too low!")
        elif guess > number_to_guess:
            print("Too high!")
    print("Congratulations! You've guessed the number.")



def sum_until_zero():
    total_sum = 0
    while True:
        num = int(input("Enter a number to add to the sum (0 to stop): "))
        if num == 0:
            break
        total_sum += num
    print(f"The total sum is: {total_sum}")







# nums=[1,2,3,4,5]

# def show(list):
#     first = list[0]
#     last = list[4]

#     return first, last

# valor1,valor2 =show(nums)
    
# print(valor1,valor2)




# sapo = lambda s1,s2: s1 * s2
# result = sapo(5,5)

# print(f"Hay {result} sapos")





def menu():
    while True:
        print("\n====== MENÚ PRINCIPAL ======")
        print("1. Contar del 1 al 10")
        print("2. Sumatoria del 1 al n.")
        print("3. Tabla de multiplicar.")
        print("4. Contador regresivo con while.")
        print("5. Adivina el número (usar random).")
        print("6. Sumar hasta que el usuario escriba 0.")
        print("7. Salir")

        choice = input("Elige una opción (1-7): ")

        if choice == "1":          
           count()
        elif choice == "2":
            summation()
        elif choice == "3":
            table()
        elif choice == "4":
            countdown()
        elif choice == "5":
            guess_number()
        elif choice == "6":
            sum_until_zero()
        elif choice == "7":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")
menu()


