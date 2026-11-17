import random
gameState = 1
P1orP2 = 0 #1 for P1 | 2 for P2 | 0 for not yet chosen
winnerFound = False
def choseFirstPlayer():
    global P1orP2
    temp = random.randint(1,2) #random choice of 1 or 2 for P1 or P2
    if temp == 1 :
        return 1
    elif temp == 2: 
        return 2
    else :
        return 0
    
def resetGameState(): #set start of turns to 1 
    global gameState
    gameState = 1
    global P1orP2
    P1orP2 = choseFirstPlayer()
    
def currentTurn(turn):
    global P1orP2
    if turn == 1 : #player 1 
        P1orP2 = 1
        return 1
    elif turn == 2 : #player 2
        P1orP2 = 2
        return 2
    else:
        return 0

def isHit(shipBoard, hitsBoard):
    incrementGameState()
    coord = input("\nEnter coordinate: ") #input should be x,y no spaces
    print("")
    global P1orP2 #set to other other players turn
    if P1orP2 == 1: 
        P1orP2 = 2
    elif P1orP2 == 2:
        P1orP2 = 1
    else :
        P1orP2 == 0
    
    if shipBoard[coord] == '~' : #player chose water
        print("Hit Missed!\n")
        hitsBoard[coord] = 'o'
        return False #true and false not used yet can get rid if not needed
    else : 
        print("Enemy Ship Hit!\n") #player chose location of a ship
        hitsBoard[coord] = 'X'
        return True

def incrementGameState() : #increase turn count
    global gameState
    gameState += 1

"""
to do:
def winCheck(): check if number of X's is equal to number of all the symbols that represent the ships
def placeShip(): place the different types of ships on the two ship boards
printboards(): print the boards of the current players hits
some error handling on placing ships making sure it is not out of bounds and not sure what else
maybe more functions are needed not sure

"""





