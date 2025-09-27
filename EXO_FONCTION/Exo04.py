# from random import randint

# def numbr():
#     numbers = [1, 2, 3, 4, 5, 6]
#     index = randint(0, len(numbers) - 1)
#     return (numbers[index])

# nums = []
# n = randint(1,6)

# for _ in range(n):
#     nums += str(numbr())

# print(nums)

# ---------------------------------------------------------------
# Correction

from random import randint

def generate_integers_list(n):
    integers_list = []
    for _ in range (n):
        integers_list.append(randint(1,6))
    return integers_list

print(generate_integers_list(6))
print(generate_integers_list(10))
print(generate_integers_list(0))