marks=list(map(int,input().split(",")))
result=False
for i in marks:
    if i>35:
        result=True
    if result==False:
        break
if result==False:
    
    print("failed")        
else:
    print("passed")
        

    