
print("Equipment Repair Cost Calculator")

hours = float(input("Enter labour hours: "))
rate = 65
parts = float(input("Enter parts cost: "))

total = (hours * rate) + parts

print("Total repair cost:", total)


name = input("Enter your name: ")
print("Hello", name, "please submit the repair request for approval.")

if total <500:
    print("Your repair request is approved.")
elif total >= 500 and total <= 1000:
        print("Supervisor approval is required for your repair request.")
else:
    print("Manager approval is required for your repair request.")