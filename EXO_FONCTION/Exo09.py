# def calcul(prix):
#     TVA = 0.21
#     tva = prix*TVA
#     total = prix + tva
#     return total

# prix_utilisateur = float(input("Veuillez rentrer le prix: "))
# total_utilisateur = calcul(prix_utilisateur)
# print(total_utilisateur)

# ----------------------------------------------------------------
# Correction 1

# def add_vat(price):
#     return price * 1.21

# ----------------------------------------------------------------
# Correction 2 / Possibilité1

def add_vat(price):
    return price * 1.21

def sum_price_ttc(prices):
    total = 0
    for price in prices:
        total += add_vat(price)
    return total

# ----------------
# Possibilité2

def sum_price_ttc(prices):
    total = 0
    for price in prices:
        total += price
    
    total = add_vat(total)
    return total

# ----------------
# Possibilité3

def sum_price_ttc(prices):
    total = sum(prices)
    return add_vat(total)

print(sum_price_ttc([1, 1]))