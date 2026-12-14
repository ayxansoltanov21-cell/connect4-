import os, sys
import random

board = []
for i in range(6):
    board.append([" "] * 7)
names = {"X":"Player 1", "O":"Player 2"}
scores = {"X":0, "O":0, "draw":0}
turn = "X"
starter = "X"
debug = False

def ReadName(p, default):
    n = input("Name for "+p+" (Enter = "+default+"): ").strip()
    if n == "":
        return default
    return n[:14]

def PrintBoard():
    print()
    print("  1   2   3   4   5   6   7")
    for r in range(6):
        line = "|"
        for c in range(7):
            line = line + " " + board[r][c] + " |"
        print(line)
    print("+---+---+---+---+---+---+---+")
    print()

def CheckWin(p):
    # horizontal
    for r in range(6):
        for c in range(4):
            if board[r][c]==p and board[r][c+1]==p and board[r][c+2]==p and board[r][c+3]==p:
                return True
    # vertical
    for r in range(3):
        for c in range(7):
            if board[r][c]==p and board[r+1][c]==p and board[r+2][c]==p and board[r+3][c]==p:
                return True
    # diagonal down-right
    for r in range(3):
        for c in range(4):
            if board[r][c]==p and board[r+1][c+1]==p and board[r+2][c+2]==p and board[r+3][c+3]==p:
                return True
    # diagonal up-right
    for r in range(3,6):
        for c in range(4):
            if board[r][c]==p and board[r-1][c+1]==p and board[r-2][c+2]==p and board[r-3][c+3]==p:
                return True
    return False

def Full():
    for c in range(7):
        if board[0][c] == " ":
            return False
    return True

def Play():
    global turn
    while True:
        PrintBoard()
        # print(board)
        while True:
            s = input(names[turn]+" ("+turn+"), choose a column (1-7) or q to quit: ").strip().lower()
            if s == "q":
                print("Goodbye!")
                sys.exit()
            try:
                c = int(s) - 1
            except:
                print("Please enter a number from 1 to 7.")
                continue
            if c < 0 or c > 6:
                print("Column must be between 1 and 7.")
                continue
            if board[0][c] != " ":
                print("Column "+str(c+1)+" is full. Choose another.")
                continue
            break
        for r in range(5,-1,-1):
            if board[r][c]==" ":
                board[r][c]=turn
                break
        if CheckWin(turn):
            PrintBoard()
            print(names[turn]+" ("+turn+") wins!")
            scores[turn] = scores[turn] + 1
            return
        if Full():
            PrintBoard()
            print("It's a draw!")
            scores["draw"] += 1
            return
        if turn == "X":
            turn = "O"
        else:
            turn = "X"

print("=== Connect 4 ===")
names["X"] = ReadName("X", "Player 1")
names["O"] = ReadName("O", "Player 2")
while True:
    for r in range(6):
        for c in range(7):
            board[r][c] = " "
    turn = starter
    Play()
    print("Score: "+names["X"]+" "+str(scores["X"])+" - "+str(scores["O"])+" "+names["O"]+" (draws: "+str(scores["draw"])+")")
    a = input("Play again? (y/n): ")
    if a.strip().lower() != "y":
        break
    if starter == "X": starter = "O"
    else: starter = "X"
print("Thanks for playing!")
