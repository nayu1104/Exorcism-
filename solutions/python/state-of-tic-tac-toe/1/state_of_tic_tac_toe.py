def gamestate(board):
    return d(board) 

    




def win(board):
    x=False
    y=False
    
    for i in range(0,3,1):
        if board[i] == "XXX":
            x=True
        elif board[i] == "OOO":
            y=True
        elif board[0][i]==board[1][i]==board[2][i]=='X':
            x=True
        elif board[0][i]==board[1][i]==board[2][i]=='O':
            y=True

    if board[0][0]==board[1][1]==board[2][2]!= " ":
        if board[0][0]=="X":x=True
        else:y=True
    elif board[0][2]==board[1][1]==board[2][0]!= " ":
        if board[0][2]=="X":x=True
        else:y=True
    if x and y:
        raise ValueError("Impossible board: game should have ended after the game was won")
    x_count=("".join(board).count("X"))
    o_count=("".join(board).count("O"))
    if x and x_count-o_count!=1:
        raise ValueError("Impossible board: game should have ended after the game was won")
    if y and o_count!=x_count:
        raise ValueError("Impossible board: game should have ended after the game was won")
        
    if x or y:
        return "win"

def d(board):
    valid(board)
    s=win(board)
    if s == "win":
        return s
    else:
        for i in board:
            if " " in i:return "ongoing"
        return "draw"
   

def valid(board):
    x=0
    y=0
    for i in board:
        x= x + i.count("X")
        y= y+ i.count("O")
    if x-y > 1:
        raise ValueError("Wrong turn order: X went twice")
    if y-x >=1:
        raise ValueError("Wrong turn order: O started")
        
    
        



    