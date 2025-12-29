Speed=int(input())
if Speed<=60:
    print("No Fine")
elif Speed>60 and Speed<80:
    print("Small Fine")
else:
    print("Heavy Fine")
