n=int(input())
num=n
sum=0
while(num>0):
    d=num%10
    sum=sum*10+d
    num//=10
print(sum)
