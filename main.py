import gamelogic 
#for ship board use ~ for water, - for horizontally placed ships and | for vertically placed ships
#for hits board use o for miss and X for hit
player1ShipBoard = {} #stores player 1s ship locations
player1HitsBoard = {} #stores player 1s chosen hits

player2ShipBoard = {} #stores player 2s ship locations
player2HitsBoard = {} #stores player 2s chosen hits

def initalizeGame(): #
    global player1ShipBoard 
    player1ShipBoard = createBoard(player1ShipBoard)
    global player1HitsBoard 
    player1HitsBoard = createBoard(player1HitsBoard)

    global player2ShipBoard
    player2ShipBoard = createBoard(player2ShipBoard)
    global player2HitsBoard 
    player2HitsBoard = createBoard(player2HitsBoard)

    gamelogic.resetGameState()

def createBoard(board): #create empty boards
    board = {}
    for x in range(10):
        for y in range(10):
            tempx = x+1
            tempy = y+1
            coord = str(f"{tempx},{tempy}")
            board[coord] = "~"
    return board

initalizeGame()


print("\nStarting game!\nChoosing random player first...\n")
#for testing
#player2ShipBoard["2,2"] = "-" 
#print(player2ShipBoard["2,2"])

while gamelogic.winnerFound != True :  #run until winner found
    print(f"\nTurn {gamelogic.gameState}...")

    if gamelogic.P1orP2 == 1:
        print("\nPlayer 1's Turn")
        gamelogic.isHit(player2ShipBoard, player1HitsBoard)
    elif gamelogic.P1orP2 == 2:
        print("\nPlayer 2's Turn")
        gamelogic.isHit(player1ShipBoard, player2HitsBoard)


"""
to do:
input and error handling
bit of menu touch up with instructions
probs some other stuff idk
prompt user if they want to play again
print how many turns the whole game took
"""