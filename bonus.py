service=int(input())
salary=int(input())
bonus=0
if service>=10:
    bonus=(10//100)*salary
    print(bonus+salary)
elif service>=5 and service<10:
    bonus=(5//100)*salary
    print(bonus+salary)
else:
    print(salary)
