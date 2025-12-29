def lin(lst,key):
    length=len(lst)
    for i in range(length):
        if key==lst[i]:
            return i
    return -1
lst=[24,12,11,9,22,42]
target=9
res=lin(lst,target)
print(res)