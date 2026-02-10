l=list((3,56,45,67,85,90))
print(l)
sum=0
for i in l:
    sum+=i
n=len(l)
avg=sum/n
print("sum of all the elements in",l,":",sum)
print("average of all the elements in",l,";",avg)