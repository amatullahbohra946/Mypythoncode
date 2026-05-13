f = open("file.txt")
data = f.read()
print(data)
f.close()
st = "Hello! , Have a nice day"
f1 = open("myfile.txt", "w")
f1.write(st)
f1.close()