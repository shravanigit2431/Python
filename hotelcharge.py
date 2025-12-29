days=int(input())
bill=0
if days<=2:
    bill=days*100
    print(bill)
elif days<5:
    bill=2*100+(days-2)*80
    print(bill)
else:
    bill=2*100+3*80+(days-5)*50
    print(bill)
