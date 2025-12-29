n=input()
a="#@%$^&^*(_+~?)-1234567890!"
s=""
for i in n:
    if i not in a:
        s+=i
print(s)