late=int(input())
fine=0
if late<=5:
    fine=late*2
    print(fine)
elif late>5 and late<=10:
    fine=late*3
    print(fine)
else:
    fine=late*5
    print(fine)