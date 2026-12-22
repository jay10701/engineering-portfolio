def calculate_bill(units):
    if units <= 50:
        bill = units * 2
    elif units <= 100:
        bill = (50 * 2) + (units - 50) * 3
    else:
        bill = (50 * 2) + (50 * 3) + (units - 100) * 5

    service_charge = 100

    total = bill + service_charge

    return total

while True:

    print("\nELECTRICITY BILLING SYSTEM")

    name = input("Enter customer name: ")

    units = float(input("Enter units consumed: "))

    total_bill = calculate_bill(units)

    print("\n------ CUSTOMER BILL ------")
    print("Customer:", name)
    print("Units consumed:", units)
    print(f"Total bill: Ksh {total_bill:.2f}")

    again = input("\nCalculate another bill? (yes/no): ")

    if again.lower() == "no":
        print("Billing system closed.")
        break