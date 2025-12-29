n=input()
t=""
for i in range(len(n)):
    if n[i]==" ":
        continue
    else:
        t+=n[i]
t=t.lower()
s=t[::-1]
print(t)
if s==t:
    print("palindrome")
else:
    print("not palindrome")