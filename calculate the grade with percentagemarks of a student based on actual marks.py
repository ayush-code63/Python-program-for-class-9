maths=int(input('Enter marks obtained in Maths:'))
eng=int(input('Enter marks obtained in English:'))
sci=int(input('Enter marks obtained in Science:'))
hin=int(input('Enter marks obtained in Hindi:'))
com=int(input('Enter marks obtained in Computer:'))
social=int(input('Enter marks obtained in Social Science:'))
total=maths+eng+sci+hin+com+social
percentage=(total/600)*100
print("Total Marks:",total)
print("Percentage:",percentage)
if percentage>=90:
    print("Grade: A")
elif percentage>=80:
    print("Grade: B")
elif percentage>=70:
    print("Grade: C")
elif percentage>=60:
    print("Grade: D")
else:
    print("Grade: F")