''' We will make the board using dictionary '''
theBoard={'7':'','8':'','9':'','4':'','5':'','6':'','1':'','2':'','3':''}

board_keys=[]
for key in theBoard:
    board_keys.append(key)

'''We will have to print the updatred board after every move in the game and thus we will make a function in which we will define the printBpoard function so that we can easily print the board everytime by calling this function.'''

def printBoard(board):
    print(board)['7']+'|'+board['8']+'|'+board['9']
    print('-+-+-')
    print(board)['4']+'|'+board['5']+'|'+board['6']
    print('-+-+-')
    print(board)['1']+'|'+board['2']+'|'+board['3']
    print('-+-+-')

#Now we will write the main function which has all the gameplay functionality

turn='x'
count=0
for i in range(10):
    printBoard(theBoard)
    print("It's you turn",+ turn "Move to which place?")
    move=input()
    if theBoard[move]=='':
        theBoard[move]=turn
        count+=1
    else:
        print("That place is already filled. \nMove to which place?" continue)
    
    #Now we will check if play x or o has won, for every 5 moves

    if count>=5:
        if theBoard['7']==theBoard['8']==theBoard['9']!='': #across the top
            print("\nGame Over.\n")
            print("****"+turn+"won. ****")
            break
        elif theBoard['4']==theBoard['5']==theBoard['6'] !='':
            printBoard(theBoard)
            print("\nGame Over.\n")
            print("****"+turn+"won. ****")
            break
        elif theBoard['1']==theBoard['2']==theBoard['3'] !='':
            printBoard(theBoard)
            print("\nGame Over.\n")
            print("****"+turn+"won. ****")
            break 
        elif theBoard['1']==theBoard['4']==theBoard['7'] !='':
            printBoard(theBoard)
            print("\nGame Over.\n")
            print("****"+turn+"won. ****")
            break 
        elif theBoard['2']==theBoard['5']==theBoard['8'] !='':
            printBoard(theBoard)
            print("\nGame Over.\n")
            print("****"+turn+"won. ****")
            break 
        elif theBoard['3']==theBoard['6']==theBoard['9'] !='':
            printBoard(theBoard)
            print("\nGame Over.\n")
            print("****"+turn+"won. ****")
            break  
        elif theBoard['1']==theBoard['5']==theBoard['9'] !='':
            printBoard(theBoard)
            print("\nGame Over.\n")
            print("****"+turn+"won. ****")
            break  
        elif theBoard['3']==theBoard['5']==theBoard['7'] !='':
            printBoard(theBoard)
            print("\nGame Over.\n")
            print("****"+turn+"won. ****")
            break   

#If neither xor O wins

if count==9:
    print("\n Game Over.\n")
    print("It is a Tie!")


    #Change play after each move
    if turn=='X':
        turn='O'
    else:
        turn='X'

#Ask if they want to restart

restart=input("Do you want to play Again(y/n)")
if restart == "y" or restart =="Y":
    for key in board_keys:
        theBoard[key]=""

    game()

if __name__=="__main__":
    game()