def merge(left,right):
    res=[]
    i,j=0,0
    n,m=len(left),len(right)
    while i<n and j<m:
        if left[i]<=right[j]:
            res.append(left[i])
            i+=1
        else:
            res.append(right[j])
            j+=1
    if j<m:
        res.extend(right[j:])
    if i<n:
        res.extend(left[i:])
    return res
def divide(arr):
    if len(arr)<=1:
        return arr
    else:
        mid=len(arr)//2
        l_arr=arr[:mid]
        r_arr=arr[mid:]
        left=divide(l_arr)
        right=divide(r_arr)
        return merge(left,right)
arr=[4,1,3,2,7,10,5,11]
result=divide(arr)
print(result)