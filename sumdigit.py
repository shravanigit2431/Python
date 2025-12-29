n=int(input())
num=n
sum=0
while(num!=0):
    d=num%10
    sum+=d
    num//=10
while(sum!=0):
    sum+=sum%10
    sum//=10
print(sum)

    