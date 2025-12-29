n=[1,87,6,7,5,5,4,32,1,23,123,1,1,3,42,2,23,2,3,43,4,4,5]
x={}
for i in range(len(n)):
    if n[i] not in x:
        x[n[i]]=1
    else:
        x[n[i]]+=1
print(x)