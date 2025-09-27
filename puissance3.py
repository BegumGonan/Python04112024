def display_grid(grid):
    for line in range(len(grid)):
        text = f"{line} "
        for column in range(len(grid[line])):
            text += grid[line][column] + " "
        print(text)

    text = "  "
    for i in range(len(grid[0])):
        text += str(i) + " "
    print(text)

def place_token(grid, player, column):
    for line in range(len(grid) - 1 , -1, -1):
        if grid[line][column] == ".":
            if player == 1:
                grid[line][column] = "X"
            else:
                grid[line][column] = "O"
            break
    return grid

def check_vertical(grid, line, column):
    if line <= 2:
        if grid[line][column] == grid[line + 1][column] and grid[line][column] == grid[line + 2][column]:
            return True
    
    return False

def check_horizontal(grid, line, column):
    if column <= 2:
        if grid[line][column] == grid[line][column + 1] and grid[line][column] == grid[line][column + 2]:
            return True
    
    if column >= 2:
        if grid[line][column] == grid[line][column - 1] and grid[line][column] == grid[line][column - 2]:
            return True
    
    if 1 <= column <= 3:
        if grid[line][column] == grid[line][column - 1] and grid[line][column] == grid[line][column + 1]:
            return True

    return False

def check_diagonal(grid, line, column):
    if line <= 2 and column <= 2:
        if grid[line][column] == grid[line + 1][column + 1] and grid[line ][column] == grid[line + 2][column + 2]:
            return True
    
    if line >= 2 and column >= 2:
        if grid[line][column] == grid[line - 1][column - 1] and grid[line ][column] == grid[line - 2][column - 2]:
            return True
    
    if 1 <= line <= 3 and 1 <= column <= 3:
        if grid[line][column] == grid[line - 1][column - 1] and grid[line ][column] == grid[line + 1][column + 1]:
            return True

    if line >= 2 and column <= 2:
        if grid[line][column] == grid[line - 1][column + 1] and grid[line ][column] == grid[line - 2][column + 2]:
            return True
    
    if line <= 2 and column >= 2:
        if grid[line][column] == grid[line + 1][column - 1] and grid[line ][column] == grid[line + 2][column - 2]:
            return True

    if 1 <= line <= 3 and 1 <= column <= 3:
        if grid[line][column] == grid[line - 1][column + 1] and grid[line ][column] == grid[line + 1][column - 1]:
            return True
    
    return False



def check_winner(grid, column):
    # Exercice possible : utiliser un for + break
    line = 0
    while grid[line][column] == ".":
        line += 1

    if check_vertical(grid, line, column):
        return True

    if check_horizontal(grid, line, column):
        return True
    
    if check_diagonal(grid, line, column):
        return True

    return False

def play_turn(grid, player):
    display_grid(grid)
    col = int(input(f"Joueur {player}({"X" if player == 1 else "O"}), choisissez une colonne (0-4) : "))

    place_token(grid, player, col)
    
    return check_winner(grid, col)


board = [
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."],
]

display_grid(board)

winner = None
current_player = 1

while winner == None:
    # 1 - Jouer un tour de je
    # 1b - Vérifier si current_player a gagné
    if play_turn(board, current_player):
        winner = current_player

    # 2 - Switcher le joueur
    if current_player == 1:
        current_player = 2
    else:
        current_player = 1

    # current_player = 3 - current_player

display_grid(board)
print(f"Congratulations player {winner}, you won the game!")