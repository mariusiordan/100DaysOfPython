employees_data = []
asset_data = []

with open("./Input/employees.txt", "r") as employees_file:
    employees = employees_file.read().splitlines()
    print(employees)

for employee in employees:
    employee_id, name, departament = employee.split(",")

    employee_dic = {
        "id": employee_id,
        "name": name,
        "departament": departament
    }

    employees_data.append(employee_dic)

with open("./Input/computers.txt", "r") as computers_file:
    computers = computers_file.read().splitlines()
    print(computers)

for computer in computers:
    computer_id, employee_id, model, operating_system = computer.split(",")

    computer_dic = {
        "id": computer_id,
        "employee_id": employee_id,
        "model": model,
        "operating_system": operating_system
    }
    asset_data.append(computer_dic)


def menu_title():
    print("----- Asset Manager -----")
    print("1. Search employee by ID.")
    print("2. Prints reports for all employees.")
    print("3. Exit.\n")

menu_title()


while True:
    menu_title()
    user_Selection = int(input("Enter your selection: "))
    match user_Selection:
        case 1:
            user_id = input("Enter your ID: ")

            for employee in employees_data:
                if employee["id"] == user_id:
                    print(employee["name"], employee["departament"])

            for computer in asset_data:
                if computer["employee_id"] == user_id:
                    print(computer["model"], computer["operating_system"])
        case 2:
            pass

        case 3:
            print("Exiting...")
            break
        case _:
            print("Invalid selection. Please try again.")

