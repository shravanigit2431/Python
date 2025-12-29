li=[1,2,3,4]
try:
    print(li[4])
    print(li[2]+"a")
except IndexError:
    print("sdfghjkl;")
except TypeError:
    print(";lkjhgfswertyuio")
else:
    print("No Error")
finally:
    print("code")