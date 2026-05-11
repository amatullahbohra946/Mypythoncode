choice = int(input("Enter Your choice : "))
if (choice==1):

    f = float(input("Enter The Farehnite Degree : "))
    c = 5*(f-32)/9
    print(f"Your Celcius Degree is {c}")
elif(choice==2):
    c = float(input("Enter The Celcius Degree :  " ))
    f = ((9/5)*c)+32
    print(f"Your Farehnite Degree is {f}",end=" ")


