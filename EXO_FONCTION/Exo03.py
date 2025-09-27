
# def mult(num_user):
#     for num in range(1,11):
#         number = (num)*(num_user)
#         print(f"{num} x {num_user} = {number}")

# num_user = int(input("Veuille rentrez un nombre: "))
# mult(num_user)

# ------------------------------------------------------------------------------------
# Correction exo3/1 

# def table_7():
#     for n in range (1,11):
#         print(f"{n}x7={n*7}")

# table_7()

# ------------------------------------------------------------------------------------
# Correction exo3/2

def table(mult):
    for n in range (1,11):
        print(f"{n}x{mult}={n*mult}")

number = int(input("Nombre: "))
table(number)