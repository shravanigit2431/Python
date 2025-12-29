n = [1,2,3,3,2,1]
s = len(n)
def rev(arr, left, right):
    if left >= right:
        return
    arr[left], arr[right] = arr[right], arr[left]
    rev(arr, left + 1, right - 1)  
    return arr
print(rev(n, 0, s - 1))