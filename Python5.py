def sum(n):
    if(n==1):
        return 1
    return sum(n-1)+n
n = int(input("Enter The number : "))
print(f"The Sum of {n} is : {(sum(n))} ")