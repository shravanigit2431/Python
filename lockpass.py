n=int(input())
attempts=int(input())
i=0
while(i<attempts):
    li=int(input())
    if li==n:
        print("unlocked")
    else:
        print("locked")
    i+=1
