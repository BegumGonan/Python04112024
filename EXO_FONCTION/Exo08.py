# def point():
#     list_point = [".", ".", ".", ".", ".", "."]
#     n = int(-1)
#     for _ in range(len(list_point)):
#         while n != (-len(list_point) -1):
#             letter = input("Veuillez rentrez une lettre: ")
#             list_point[n] = letter
#             n = n - 1
#             print(list_point)
# point()

# -------------------------------------------------------------------------------------------
# Correction

# def replace_dot(liste, character):
#     for i in range(len(liste)-1, -1, -1):
#         if liste[i] == ".":
#             liste[i] = character
#             break
#     return liste

# print(replace_dot(["a", "b", "c", ".", "e", ".", "g"], "x"))

# -------------------------------------------------------------------------------------------
# Correction2

def replace_dot(liste, character):
    for i in range(len(liste)-1, -1, -1):
        if liste[i] == ".":
            liste[i] = character
            break
    return liste

mylist = [".", ".", ".", ".", ".", "."]
while "." in mylist:
    print(replace_dot(mylist, "x"))