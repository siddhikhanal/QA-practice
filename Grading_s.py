Grade= float(input("Enter your grade: "))
if Grade>=90:
    print("You got an A+ grade.")

elif Grade>=80:
    print("You got an A grade.")    

elif Grade>=70:
    print("You got a B+ grade.")

elif Grade>=60:
    print("You got a B grade.")

elif Grade>=50:
    print("You got a C grade.") 

elif Grade==0:
    print("you got invalid grade")

else:
    print("You got a F grade.")