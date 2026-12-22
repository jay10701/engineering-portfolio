
def calculate_voltage(current, resistance):
    return current * resistance

def calculate_current(voltage, resistance):
    return voltage / resistance

def calculate_resistance(voltage, current):
    return voltage / current

while True:

    print("\n===== ENGINEERING CALCULATOR =====")
    print("1. Calculate Voltage")
    print("2. Calculate Current")
    print("3. Calculate Resistance")
    print("4. Exit")

    choice = int(input("Select an operation: "))

    if choice == 1:
        I = float(input("Enter current (A): "))
        R = float(input("Enter resistance (Ohms): "))

        V = calculate_voltage(I, R)
        print(f"Voltage = {V:.2f} V")

    elif choice == 2:
        V = float(input("Enter voltage (V): "))
        R = float(input("Enter resistance (Ohms): "))

        if R != 0:
            I = calculate_current(V, R)
            print(f"Current = {I:.2f} A")
        else:
            print("Error: Resistance cannot be zero.")

    elif choice == 3:
        V = float(input("Enter voltage (V): "))
        I = float(input("Enter current (A): "))

        if I != 0:
            R = calculate_resistance(V, I)
            print(f"Resistance = {R:.2f} Ohms")
        else:
            print("Error: Current cannot be zero.")

    elif choice == 4:
        print("Calculator closed. Goodbye!")
        break

    else:
        print("Invalid selection. Try again.")