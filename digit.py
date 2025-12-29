n=int(input("enter"))
num=n
sum=0
ld=0
x=0
d=0
while num>0:
    ld=num%10
    sum+=ld
    num=num//10
while sum>0:
        d=sum%10
        x+=d
        sum=sum//10
print(x)