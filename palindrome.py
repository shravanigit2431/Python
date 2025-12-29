n1=int(input())
sum=0
n=n1
x=0
while n!=0:
    x=n%10
    n=n//10
    sum=sum*10+x
print(sum)
if n1!=sum:
    print("not palindrome")
else:
    print("palindrome")