from functools import reduce
def add(x,y):
    return x+y
nums=[4,6,12,13]
res=reduce(add,nums)
print(res)