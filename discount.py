rs=int(input("enter"))
discount=0
if rs>500:
    discount=(rs*20)//100
    print(rs-discount)
elif rs<=500 and rs>200:
    discount=(rs*10)//100
    print(rs-discount)
else:
    print(rs)