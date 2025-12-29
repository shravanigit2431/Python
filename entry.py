height=int(input("enter aheight"))
age=int(input("age"))
if height>=120 and age>12:
    print("allowed")
elif age<12 and height>120:
    print("allowed")
else:
    print("not allowed")