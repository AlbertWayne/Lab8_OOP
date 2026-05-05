num_employees = 0
while num_employees < 1:
    try:
        num_employees = int(input("Enter number of employees: "))
        if num_employees < 1:
            print("Error: Ensure at least one employee is entered.")
    except ValueError:
        print("Error: Please enter a valid number.")

employees = []

for i in range(num_employees):
    name = input(f"\nEnter name for employee {i+1}: ")
    
    while True:
        try:
            wage = float(input("Enter hourly wage: "))
            hours = float(input("Enter total hours worked: "))
            if wage < 0 or hours < 0:
                print("Error: Reject negative hours or wages.")
            else:
                break
        except ValueError:
            print("Error: Please enter numeric values.")

    overtime_pay = 0
    if hours > 160:
        base_hours = 160
        overtime_hours = hours - 160
        overtime_pay = overtime_hours * (wage * 1.5)
        base_salary = base_hours * wage
    else:
        base_salary = hours * wage

    employees.append({
        "name": name,
        "hours": hours,
        "base": base_salary,
        "overtime": overtime_pay
    })

print("\n--- Payroll Summary ---")
for emp in employees:
    print(f"Name: {emp['name']}")
    print(f"Total Hours: {emp['hours']}")
    print(f"Base Salary: {emp['base']:.2f}")
    if emp['overtime'] > 0:
        print(f"Overtime Pay: {emp['overtime']:.2f}")
    print("-" * 20)