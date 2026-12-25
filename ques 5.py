marks=int(input("enter your marks"))

if marks>=75:
    print("Grade: Distinction")

elif marks<75 and marks>=60:
    print("Grade: first class")

elif marks<60 and marks>=50:
    print("Grade: second class")

else:
    print("Grade: fail")
