n=int(input())
l=65
for i in range(n):
    for j in range(i+1):
        print(chr(l),end="")
    l=l+1
    print()
print()
        