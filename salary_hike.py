# Q3. Use list comprehensions to display employee salary data,
# such as - every employee is getting a 10% salary hike. You must display:
# Employee Name Current Salary Updated Salary (after 10%)



print(f'\n----Employee Salary Hike Calculator With 10% Increment----\n')

# Use a loop to ensure a valid number of employees is entered
while True:
    try:
        employeeNum = int(input("Enter The Number Of Employee: "))
        if employeeNum > 0:
            break
        else:
            print("Please enter a number greater than 0.")
    except ValueError:
        print("Invalid input! Please enter a whole number.")

employeeList: list = []

print('\n----Enter The Employee Details----\n')

# Loop to gather details for each employee
for i in range(employeeNum):
    print(f"--- Employee {i+1} ---")
    # Loop to get a valid employee name
    while True:
        empName: str = input('Enter The Employee Name: ').strip()
        if empName:  # Ensures the name is not empty
            break
        else:
            print('Invalid Name! Please enter a valid name.')

    # Loop to get a valid salary
    while True:
        try:
            salary: float = float(input(f"Enter {empName}'s Current Salary:  "))
            if salary >= 0:
                break
            else:
                print("Salary cannot be negative.")
        except ValueError:
            print('Invalid Salary! Please enter the salary in digits.')

    employeeList.append((empName, salary))

    print(f'Employee List With Current Salary:\n\n{employeeList}')

# --- Processing and Displaying happens AFTER all employees are entered ---

updatedEmpSalary = [
    (empName, current_salary, round(current_salary * 1.10, 2))
    for empName, current_salary in employeeList
]

updatedEmpSalary.sort(key=lambda x: x[0])

print('\n' + '-'*65)
print(f'{"Employee Name":<20} {"Current Salary":<20} {"Updated Salary (10% Hike)":<20}')
print('-'*65)

for empName, current, updated in updatedEmpSalary:
    print(f'{empName:<20} ₹{current:<19,.2f} → ₹{updated:<20,.2f}')

print('-'*65)
print('All Employees Got A 10% Salary Hike!')
