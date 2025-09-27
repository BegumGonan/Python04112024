min = None
max = None
numero_user = None
numero = 0

while numero_user != numero:
    numero_user = input("Veuillez rentrer un numero: ")
    numero_user = int(numero_user)
    if (numero_user < min) and (numero_user != 0):
        min = numero_user
    elif numero_user > max:
        max = numero_user

print("Le nombre max: " + str(max) + " Le nombre min: " + str(min))