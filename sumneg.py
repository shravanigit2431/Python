li=list(map(int,input().split(" ")))
sum=[]
for i in li:
    if i<0:
        continue
    else:
        sum.append(i)
print(sum)