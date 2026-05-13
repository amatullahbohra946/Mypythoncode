
import random
computer = random.choice([1,-1,0])
userstr = (input("Choose between Water/snake/gun : "))
userchoose = {"snake":1,"water":-1,"gun":0}
reversechoose = {1:"snake",-1:"water",0:"gun"}
user = userchoose[userstr]
print(f"you chose  {reversechoose[user]} \nComputer choose  {reversechoose[computer]}")
if(computer - user) == -1 or  (computer - user) == 2):
    print("you loose!")
elif(computer == -1 and user == 1):
    print("you win")
elif(computer == 0 and user == 1):
    print("you loose")
elif(computer == 1 and user == -1):
    print("you loose")
elif(computer == 1 and user == 0):
    print("You win")
elif(computer == -1 and user == 0):
    print("You loose")
elif(computer == 0 and user == -1):
    print("you win")
else:
    print("something went wrong")
    
    
    
    
    
    
    
    