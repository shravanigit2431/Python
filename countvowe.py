n=input()
vow=0
cons=0
for i in n:
    if i in "AEIOuaieou":
        vow+=1
    else:
        cons+=1
print(vow)
print(cons)