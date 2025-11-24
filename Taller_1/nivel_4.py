# Nivel 4 — Listas y Colecciones
# Objetivo: Crear, recorrer, modificar y eliminar elementos en listas.

# Lista de frutas.
# Agregar y eliminar frutas.
# Buscar un elemento en la lista.
# Lista de números y promedio.
# Números pares: guardar solo los pares.
# Eliminar duplicados.


def fruit_list():
    fruits = []
    while True:
        fruit = input("Enter a fruit to add to the list (or 'done' to finish): ")
        if fruit.lower() == 'done':
            break
        fruits.append(fruit)
    print("Your fruit list:", fruits)
      
    
def add_remove_fruit():
    fruits = []
    while True:
        action = input("Would you like to add or remove a fruit? (add/remove/done): ")
        if action.lower() == 'done':
            break
        elif action.lower() == 'add':
            fruit = input("Enter the fruit to add: ")
            fruits.append(fruit)
        elif action.lower() == 'remove':
            fruit = input("Enter the fruit to remove: ")
            if fruit in fruits:
                fruits.remove(fruit)
            else:
                print(f"{fruit} not found in the list.")
    print("Final fruit list:", fruits)


def search_element():
    element = ['apple', 'banana', 'cherry', 'date']
    element_to_search = input("Enter the element to search for: ")
    element_to_search = element_to_search.lower()
    if element_to_search in element:
        print(f"{element_to_search} is in the list.")
    else:
        print(f"{element_to_search} is not in the list.")


def number_list_average():
    numbers = []
    while True:
        num = input("Enter a number to add to the list (or 'done' to finish): ")
        if num.lower() == 'done':
            break
        numbers.append(float(num))
    if numbers:
        average = sum(numbers) / len(numbers)
        print(f"The average of the numbers is: {average}")
    else:
        print("No numbers were entered.")


def save_even_numbers():
    even_numbers = []
    while True:
        num = input("Enter a number (or 'done' to finish): ")
        if num.lower() == 'done':
            break
        num = int(num)
        if num % 2 == 0:
            even_numbers.append(num)
    print("Even numbers saved:", even_numbers)


def remove_duplicates():
    items = []
    while True:
        item = input("Enter an item to add to the list (or 'done' to finish): ")
        if item.lower() == 'done':
            break
        if item not in items:
            items.append(item)
        else:
            print(f"{item} is already in the list, not adding.")
    print("List without duplicates:", items)





def menu():
    while True:
        print("\n====== MENÚ PRINCIPAL ======")
        print("1. Lista de frutas.")
        print("2. Agregar y eliminar frutas.")
        print("3. Buscar un elemento en la lista.")
        print("4. Lista de números y promedio.")
        print("5. Números pares: guardar solo los pares.")
        print("6. Eliminar duplicados.")
        print("7. Salir")

        choice = input("Elige una opción (1-7): ")

        if choice == "1":          
           fruit_list()
        elif choice == "2":
            add_remove_fruit()
        elif choice == "3":
            search_element()
        elif choice == "4":
            number_list_average()
        elif choice == "5":
            save_even_numbers()
        elif choice == "6":
            remove_duplicates()
        elif choice == "7":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")
menu()  