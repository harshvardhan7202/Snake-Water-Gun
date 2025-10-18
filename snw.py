import random 

# 1 for snake
# -1 for water 
# 0 for gun


computerchoice = random.choice([-1,0,1]) # To choose random number
youstr = input("Enter your choice : ")
youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

you = youDict[youstr]

print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computerchoice]}")
if(computerchoice == you):
    print("It's a draw")

else: 
    if(computerchoice == -1 and you == 1):
        print("You Win!")

    elif(computerchoice == -1 and you == 0):
        print("You Lose!")

    elif(computerchoice == 1 and you == -1):
        print("You Lose!")
                                                                                                 
    elif(computerchoice == 1 and you == 0):
        print("You Win!")

    elif(computerchoice == 0 and you == -1):
        print("You Win!")

    elif(computerchoice == 0 and you == 1):
        print("You Lost!")

    else:
        print("Something went wrong!")  