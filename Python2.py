#recursion function who calls itself 
def Factorial(n):
   if(n==1 or n==0):
     return 1 
   return(n*Factorial (n-1))
n = int(input("Enter a Number : "))
print(f"The Factorial of {(Factorial(n))}")