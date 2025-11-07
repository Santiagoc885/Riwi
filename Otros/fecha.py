from datetime import date

# Obtiene el año actual automáticamente
current_year = date.today().year

try:
    birth_year = int(input("¿En qué año naciste? "))

    # Valida que el año tenga sentido
    if birth_year > current_year:
        print("No puedes haber nacido en el futuro.")
    else:
        age = current_year - birth_year
        print(f"Tienes {age} años de edad.")
except ValueError:
    print("Por favor, ingresa un número válido para el año.")

 