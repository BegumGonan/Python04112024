TENTATIVE_NUMBER = 3
PASSWORD = "Pyth0n"
mdp = input("Entrez le mot de passe: ")
tentative = 1

while (mdp != PASSWORD) and (tentative < TENTATIVE_NUMBER):
    mdp = input("Mot de passe incorect. Entrez le mot de passe: ")
    tentative = tentative + 1
if mdp == PASSWORD:
    print("Mot de passe valide.")
else:
    print("Mot de passe erroné. Nombre de tentatives: " + str(tentative))