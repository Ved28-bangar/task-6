Grade = int(input("Enter your marks: "))
if(Grade>=90):
    print("Grade=A")
elif(90>Grade>=80):
    print("Grade:B")
elif(80>Grade>=70):
    print("Grade:c")
elif(70>Grade>=60):
    print("Grade:d")
elif(Grade>60):
    print("Grade:f")
else:
    print("enter marks from 0 to 100")