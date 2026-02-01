num_1=int(input("Enter the first number:"))
num_2=int(input("Enter the second number:"))
operand=input("enter the symbol of operand{+,-,*,/}:")
if operand == "+":
    print("Sum of",num_1,"and",num_2,"is:",num_1+num_2)
elif operand == "-":
    print("Substraction of",num_2,"from",num_1,"is:",num_1-num_2)
elif operand == "*":
    print("multiplication of ",num_1,"and",num_2,"is:",num_1*num_2)
elif operand == "/":
    print("Division of",num_1,"by",num_2,"is:",num_1//num_2)
else:
    print("Operand is not mentioned in option.")