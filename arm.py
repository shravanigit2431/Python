n=int(input())
sum=0
s=0
num=n
l=len(str(n))
while(n>0):
    s=n%10
    sum+=s**l
    n=n//10
if num==sum:
    print("armst")
else:
    print("not arm")