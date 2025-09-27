# from random import randint

# def random_card():
#     values = ["As", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Valet", "Dame", "Roi"]
#     index = randint(0, len(values)-1)
#     return values[index]

# print(random_card())

# ------------------------------------------------------------------------------------------------

# from random import randint

# def random_card():
#     values = ["As", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Valet", "Dame", "Roi"]
#     index = randint(0, len(values)-1)
#     return values[index]

# def random_card_list(num_cards):
#     card_list = []
#     for _ in range(num_cards):
#         card_list.append(random_card())
#     return card_list

# print(random_card_list(7))

# ------------------------------------------------------------------------------------------------

from random import randint

def random_card():
    values = ["As", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Valet", "Dame", "Roi"]
    index = randint(0, len(values)-1)
    return values[index]

def random_card_list(num_cards):
    card_list = []
    for _ in range(num_cards):
        card_list.append(random_card())
    return card_list

def count_in_list(list, value):
    total = 0
    for index in range(len(list)):
        if list[index] == value:
            total += 1
    return total

def compare_cards(card_list):
    max_count = 0
    for card in card_list:
        card_count = count_in_list(card_list, card)
        if card_count > max_count:
            max_count = card_count
    if max_count >= 5:
        return "Poker"
    elif max_count == 4:
        return "Carré"
    elif max_count == 3:
        return "Brelan"
    elif max_count == 2:
        return "Paire"
    else:
        return "Rien"

cardlist = random_card_list(5)
print(cardlist)
print(compare_cards(cardlist))