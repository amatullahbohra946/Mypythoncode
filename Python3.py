def greatest(a ,b ,c):
    
    if(a>b and a>c):
      return a 
    if(b>a and b>c):
      return b
    if(c>b and c>a):
      return c
a = int(input("Enter Number a : "))
print(a) 
b = int(input("Enter Number b : "))
print(b)
c = int(input("Enter Number c : ")) 
print(c)     
print(greatest(a,b,c))