n1=int(input())
n2=int(input())
sum=0
if n1<n2:
    for i in range(n1,n2+1):
        if i%2==0:
            sum+=i
    print(sum)
elif n2<n1:
    for i in range(n2,n1+1):
        if i%2!=0:
            sum+=i
    print(sum)
else:
    print("equal")