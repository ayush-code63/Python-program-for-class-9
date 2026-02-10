num=int(input("Enter the number:"))
squares_sum=0
for i in range(1,num+1):
    squares_sum+=i**2
print("The sum of squares of first",num,"natural numbers is:",squares_sum)