# def count_letter(word, letter):
#     count = 0
#     for l in word:
#         if l == letter:
#             count += 1
#     return count

# print(count_letter("cacao", "c"))
# print(count_letter("kayak", "a"))
# print(count_letter("omniscience", "w"))

# --------------------------------------------------

def count_letter(word, letter):
    return word.count(letter)

print(count_letter("cacao", "c"))
print(count_letter("kayak", "a"))
print(count_letter("omniscience", "w"))