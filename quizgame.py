print("Welcome to my Computer Quiz Game!")

playing =input("Do you want to play a game?\n")

if playing == "no":
    quit()
else:
    print("Let's begin the game!")
score =0
answer=input("What does CPU stands for?\n")
if answer == "central processing unit":
    print('Correct!')
    score+=1
else:
    print('Incorrect!')
answer = input("What does GPU stands for?\n")
if answer == "graphical processing unit":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')
answer = input("What does RAM stands for?\n")
if answer == "random access memory":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')
answer = input("What does ROM stands for?\n")
if answer == "read only memory":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')
answer = input("What does LAN stands for?\n")
if answer == "local area network":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')

print(f"you got {str(score)} questions correct")