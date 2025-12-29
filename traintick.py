age = int(input("Enter age: "))
fare = int(input("Enter fare: "))

if age < 12:
    concession = (50/100) * fare   # or 0.5 * fare
    print(f"Concession fare: {concession}")
elif age >= 60:
    concession = (40/100) * fare   # or 0.4 * fare
    print(f"Concession fare: {concession}")
else:
    print(f"No concession, fare: {fare}")
