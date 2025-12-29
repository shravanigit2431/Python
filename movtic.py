age=int(input())
movietype=input()
if age<13 and movietype=="U":
    print(5)
elif age<13 and movietype=="UA":
    print(5)
elif age<13 and movietype=="A":
    print("Not Allowed")
elif age>=13 and age<20:
    print("7 rs")
elif age>=20 and age<60 and movietype=="A":
    print("10 rs")
elif age>=60 and movietype=="S" or movietype=="U":
    print("6 rs")
else:
    print()
    
    
    