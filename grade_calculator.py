def calculate_average(mark1, mark2, mark3):
    total = mark1 + mark2 + mark3
    average = total / 3
    return total, average

def calculate_grade(average):
    if average >= 70:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "E"

while True:
    print("\nSTUDENT RESULTS SYSTEM")

    name = input("Enter student name: ")

    mark1 = float(input("Enter Mathematics marks: "))
    mark2 = float(input("Enter Physics marks: "))
    mark3 = float(input("Enter Programming marks: "))

    total, average = calculate_average(mark1, mark2, mark3)

    grade = calculate_grade(average)

    print("\n--- STUDENT REPORT ---")
    print("Name:", name)
    print("Total marks:", total)
    print(f"Average: {average:.2f}")
    print("Grade:", grade)

    if average >= 40:
        print("Result: PASSED")
    else:
        print("Result: FAILED")

    again = input("\nCalculate another student? (yes/no): ")

    if again.lower() == "no":
        print("System closed.")
        break