import os
os.makedirs("Tables" ,exist_ok = True)
for i in range(1,21):
    file = open(f"Tables/Tables_{i}.txt","w")
    for j in range (1,11):
        tables = (f"{i} x {j} = {i*j}\n")
        file.write(str(tables))
        
      
        

file.close()        
        
    
        
        
    
     
        
    
    
