vehicle = input("Enter vehicle type: ").lower()
number = input("Enter vehicle number: ")
hours = float(input("Enter parking duration: "))

if vehicle == "two-wheeler":
    fee = hours * 20
elif vehicle == "four-wheeler":
    fee = hours * 50
elif vehicle == "heavy vehicle":
    fee = hours * 100
else:
    fee = 0
    print("Invalid vehicle type")

print("Vehicle:", vehicle)
print("Vehicle Number:", number)
print("Duration:", hours, "hours")
print("Parking Fee: Rs.", fee)