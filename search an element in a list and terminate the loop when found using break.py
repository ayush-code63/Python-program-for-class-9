l=[12,45,67,456,987,0,12,3,46,7]
element=987
print("elements:",l)
print("Target to find",element)
for i in l:
    print("element:",i)
    if i==element:
        break
print("element",element,"founded")