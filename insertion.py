def insertion(arr):
    n=len(arr)
    for i in range(1,n):
        k=arr[i]
        j=i-1
        while j>=0 and arr[j]>k:
            arr[j+1]=arr[j]
            j-=1
        else:
            arr[j+1]=k
    return arr
arr=[4,2,10,8,12,1]
print(insertion(arr))