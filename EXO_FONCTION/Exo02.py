# number_list = [
#     [1, 2, 3],
#     [4, 5 , 6],
#     [7, 8, 9]
# ]

# def add(number_list):
#     reponse = 0
#     for line in range(len(number_list)):
#         for colomn in range(len(number_list[line])):
#             reponse += number_list[line][colomn]
#     return reponse

# print(add(number_list))

# ------------------------------------------------------------------------------------

number_list = [
    [1, 2, 3],
    [4, 5 , 6],
    [7, 8, 9]
]

def sum_number(grid):
    total = 0
    for line in grid:
        total += sum(line)
    return total

print(sum_number(number_list))