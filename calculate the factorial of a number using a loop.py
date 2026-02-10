num =int(input("Enter a number: "))
fact=1
if num==1 or num==0:
    print("Factorial of", num, "is", fact)
else:
    for i in range(num,1,-1):
        fact*=i
    print("Factorial of", num, "is", fact)
