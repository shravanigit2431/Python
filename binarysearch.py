def bin_search(lst, target):
    l = 0
    r = len(lst) - 1
    while l <= r:
        mid = (l + r) // 2
        if lst[mid] == target:
            return mid
       
        elif lst[mid] < target:
            l = mid + 1
        else:
            r = mid - 1
  
    return -1

lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
target = 5

res = bin_search(lst, target)
print(res)
