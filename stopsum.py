n=list(map(int,input().split(" ")))
stop=int(input())
sum=0
for i in n:
    if sum<stop:
        sum+=i
print(sum)