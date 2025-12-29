n=input()
l=[]
for i in range(len(n)):
    ans=""
    for j in range(i+1):
        ans+=n[i]
    l.append(ans)
    print()
print(l)
