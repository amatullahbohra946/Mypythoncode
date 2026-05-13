import random
def game():
    print("You are playing a game")
    score = random.randint(1,670)
    f = open("Hi-Score.txt")
    hiscore = f.read()
    if(hiscore != ""):
        hiscore = int(hiscore)
    else:
        hiscore = 0
    print(f"Your score is {score}")
    if(score>hiscore):
        with open("Hi-Score.txt" ,"w") as f:
            f.write(str(score))
game()            
        

    
        
    
   
    