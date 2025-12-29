li=list(map(int,input().split(" ")))
target=int(input())
max_count=0
maxi=[]
for i in range(len(li)):
    n=li[i]
    ans=n
    if n not in max:
        max.append(n)
    else:
        ans+=n
    
if ans==target:
    print("magical")
else:
    print("not")