# Step 1 - Initialize sample employee data
employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
    102: {'name': 'John', 'age': 32, 'department': 'IT', 'salary': 60000},
    103: {'name': 'Alice', 'age': 28, 'department': 'Finance', 'salary': 55000}
}

# Step 2 - Main Menu function
def main_menu():
    while True:
        print("\nEmployee Management System Menu:")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")
        
        choice = input("Please enter your choice (1-4): ")

        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            print("Thank you for using the Employee Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# Step 3 - Add Employee Function
def add_employee():
    print("\nAdd New Employee")

    # Input Employee Details
    emp_id = int(input("Enter Employee ID: "))
    
    # Ensure unique Employee ID
    if emp_id in employees:
        print("Employee ID already exists. Please try again with a different ID.")
        return
    
    name = input("Enter Employee Name: ")
    age = int(input("Enter Employee Age: "))
    department = input("Enter Employee Department: ")
    salary = float(input("Enter Employee Salary: "))

    # Add the new employee to the dictionary
    employees[emp_id] = {
        'name': name,
        'age': age,
        'department': department,
        'salary': salary
    }

    print(f"Employee {name} successfully added!")

# Step 4 - View All Employees Function
def view_employees():
    if not employees:
        print("\nNo employees available.")
    else:
        print("\nEmployee Details:")
        print(f"{'ID':<10}{'Name':<20}{'Age':<5}{'Department':<15}{'Salary':<10}")
        print("-" * 60)
        for emp_id, details in employees.items():
            print(f"{emp_id:<10}{details['name']:<20}{details['age']:<5}{details['department']:<15}{details['salary']:<10}")
            
# Step 5 - Search Employee by ID Function
def search_employee():
    emp_id = int(input("\nEnter Employee ID to search: "))
    
    if emp_id in employees:
        details = employees[emp_id]
        print(f"\nEmployee Found: ")
        print(f"ID: {emp_id}")
        print(f"Name: {details['name']}")
        print(f"Age: {details['age']}")
        print(f"Department: {details['department']}")
        print(f"Salary: {details['salary']}")
    else:
        print("Employee not found.")

# Run the program
if __name__ == "__main__":
    main_menu()
