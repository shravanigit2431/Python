n=input()
h=len(n)
if h>=8:
    print("strong")
elif h>=5 and h<8:
    print("medium")
else:
    print("weak")