print("Tip calculator")

bill = float(input("Enter the bill amount (₹): "))
tip_percent = float(input("Enter the tip percentage (%): "))
people = int(input("Enter the number of people: "))

#calculate tip and total
tip = bill * (tip_percent / 100)
total = bill + tip
per_person = total / people

#show results
print(f"Tip: ₹{tip:.2f}")
print(f"Total: ₹{total:.2f}")
print(f"Per Person: ₹{per_person:.2f}")