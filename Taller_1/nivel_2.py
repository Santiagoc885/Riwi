# Nivel 2 — Condicionales (Decisiones)
# Objetivo: Comprender y aplicar estructuras if, elif, else.

# Mayor de edad.
# Número positivo, negativo o cero.
# Par o impar.
# Calculadora básica con +, -, *, /.
# Clasificador de notas (Excelente, Aprobado, Reprobado).
# Comparador de tres números: mayor y menor.



def age():

    print("\n-------------------- EDAD -------------------")

    age = int(input("Enter your age: "))

    if age <= 17:
        print("You are underage")
    else:
        print("You are of legal age")


def number():

    print("\n----- NUMERO POSITIVO, NEGATIVO O CERO -----")

    num = int(input("Enter a number: "))

    if num > 0:
        print("Your number is positive")
    elif num < 0:
        print("Your number is negative")
    else:
        print("Your number is cero")


def par_impar():
    print("\n--------------- PAR O IMPAR ---------------")

    numA = int(input("Enter your number: "))

    if numA %2 == 0:
        print("Your number is pair")
    else:
        print("Your number is odd")


    

def calculator():

    print("\n------------ CALCULADORA BASICA -------------")

    while True:
        print("\n")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir \n")

        option = input("Choose a number: ")

        if option == 5:
            print("You get out")
            break
        
        num1 = float(input("\nEnter your number 1: "))
        num2 = float(input("Enter your number 2: "))
        print("\n")

        if option == "1":
            print(f"Sum result: {num1} + {num2} =  {num1 + num2}")

        elif option == "2":
            print(f"Rest result: {num1} - {num2} = {num1 - num2}")

        elif option == "3":
            print(f"Multiplication result: {num1} * {num2} = {num1 * num2}")

        elif option == "4":
            if num2 != 0:
                print(f"Division result: {num1} / {num2} = {num1 / num2}")

            else:
                print("Error: You cannot divide by zero.")
        else:
            print("Invalid option. Please try again.")



def classifier():
    print("\n------------ CLASIFICADOR DE NOTAS -------------")

    grade1 = float(input("Enter your grade 1: "))
    grade2 = float(input("Enter your grade 2: "))
    grade3 = float(input("Enter your grade 3: "))
    grade4 = float(input("Enter your grade 4: "))
    grade5 = float(input("Enter your grade 5: "))


    total = grade1 + grade2 + grade3 + grade4 + grade5
    average = total / 5
    print("\n")

    if average <3:
        print("Failed")
    elif average >=4.5:
        print("Excellent")
    elif average >= 3:
        print("Approved")

    print(f"Your average is: {average}")



def compare():
    print("\n----------- COMPARADOR DE 3 NÚMEROS -----------")

    numberA = 0 





































def menu():
    while True:
        print("\n====== MENÚ PRINCIPAL ======")
        print("1. Edad")
        print("2. Numero positivo, negativo o cero")
        print("3. Par o Impar")
        print("4. Calculadora basica")
        print("5. Promedio")
        print("6. Comparar 3 numeros")
        print("7. Salir")

        choice = input("Elige una opción (1-7): ")

        if choice == "1":
            age()
        elif choice == "2":
            number()
        elif choice == "3":
            par_impar()
        elif choice == "4":
            calculator()
        elif choice == "5":
            classifier()
        elif choice == "6":
            compare()
        elif choice == "7":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")
menu()