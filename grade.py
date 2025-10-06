n1=int(input("Enter the marks of course 1: "))
n2=int(input("Enter the marks of course 2: "))
n3=int(input("Enter the marks of course 3: "))
n4=int(input("Enter the marks of course 4: "))
n5=int(input("Enter the marks of course 5: "))
avg=(n1+n2+n3+n4+n5)/
print("Average marks:",avg)
if avg>=90:
    print("Grade A")
elif avg>=80:
    print("Grade B")
elif avg>=70:
    print("Grade C")
elif avg>=60:
    print("Grade D")
else:
    print("Grade F")