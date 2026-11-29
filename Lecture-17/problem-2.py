input_file = "Lecture-17/tttt.in"
output_file = "Lecture-17/tttt.out"


def isWinner(player,board): 
    # check in row 
    for row in range(3): 
        if board[row][0] == board[row][1] == board[row][2] == player: 
            return True 

    # check in col 
    for col in range(3): 
        if board[0][col] == board[1][col] == board[2][col] == player: 
            return True 

    # diagonals 
    if board[0][0] == board[1][1] == board[2][2] == player: 
        return True 

    if board[0][2] == board[1][1] == board[2][0] == player: 
        return True 

    return False 

board = [] 
single_winners = 0 
dual_winners = 0 
with open(input_file,"r") as file: 
    contents = file.readlines()
    for line in contents: 
        board.append(list(line.strip()))

players = set({})
for row in board: 
    for player in row: 
        players.add(player)

for player in players: 
    print(f"{player}-{isWinner(player,board)}")