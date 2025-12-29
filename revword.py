n=input()
ams=' '
li=n.split(" ")
for i in li:
    ams+=i[::-1]
print(ams)
