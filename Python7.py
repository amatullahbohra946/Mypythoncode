def list_strip(l,word):
    n = []
    for items in l:
        if not(items == word):
            n.append(items.strip(word))
    return n 
l = ["Amatullah", "Anna" , "Amna"]
print(list_strip(l,"na"))
    