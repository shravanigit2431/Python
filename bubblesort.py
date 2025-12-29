def bubble(lst):
    n=len(lst)
    for i in range(n):
        for j in range(n-i-1):
            if lst[j]>lst[j+1]:
                lst[j],lst[j+1]=lst[j+1],lst[j]
    return lst
lst=[8, 6, 1, 3, 4, 7, 2, 9]
res=bubble(lst)
print(res)