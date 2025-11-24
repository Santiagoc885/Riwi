# def buscar_usuario(id):
#     usuarios = {1: "Santiago", 2: "Laura"}
#     return usuarios.get(id, None)

# print(buscar_usuario(3))  # Output: None



for n in range(1, 101):
    if n % 3 == 0 and n % 5 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)        