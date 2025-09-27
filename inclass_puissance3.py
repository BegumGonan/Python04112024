board = [
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."]
]

def display_grid(grid):
    for line in range(len(grid)):
        dsp_line = str(line) + " "
        for column in range(len(grid[line])):
            dsp_line += grid[line][column] + " "
        print(dsp_line)

    dsp_column = " "
    for column in range(len(grid[0])):
        dsp_column += " " + str(column)
    print(dsp_column)


display_grid(board)

