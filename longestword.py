n=input()
count=0
li=n.split(" ")
s=len(li[0])
t=len(li[1])
u=len(li[2])
if s>t and s>u:
    print(li[0])
elif t>u:
    print(li[1])
else:
    print(li[2])
    

    
