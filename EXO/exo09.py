from random import randint

nb1 = randint(1, 6)
nb2 = randint(1, 6)
nb3 = randint(1, 6)
print(str(nb1) + " - " + str(nb2) + " - " + str(nb3))

while (nb1 != nb2) or (nb1 != nb3):
    nb1 = randint(1, 6)
    nb2 = randint(1, 6)
    nb3 = randint(1, 6)
    print(str(nb1) + " - " + str(nb2) + " - " + str(nb3))