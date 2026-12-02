import os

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


with open("./Output/template.txt", "r") as template_file:
    template = template_file.read()                      # the template as ONE string

def menu_title():
    print("\n----- Asset Manager -----")
    print("1. Search employee by ID.")
    print("2. Prints reports for all employees.")
    print("3. Exit.\n")


def find_employee(user_id):
    for employee in employees_data:
        if employee["id"] == user_id:
            print("===== EMPLOYEE REPORT =====")
            print(f"ID:         {employee['id']}")
            print(f"Name:       {employee['name']}")
            print(f"Department: {employee['departament']}\n")

def find_asset_by_user_id(user_id):
    for computer in asset_data:
        if computer["employee_id"] == user_id:
            print(f"Computer ID:     {computer['id']}")
            print(f"Model:           {computer['model']}")
            print(f"Operating System:{computer['operating_system']}\n")

def build_report(employee):
    computer_lines = []
    for computer in asset_data:
        if computer["employee_id"] == employee["id"]:     # this computer belongs to this employee
            computer_lines.append(f"  - {computer['id']}  {computer['model']}  {computer['operating_system']}")

    if computer_lines:
        computers_text = "\n".join(computer_lines)
    else:
        computers_text = "  (no computers)"

    report = template.replace("[ID]", employee["id"])
    report = report.replace("[NAME]", employee["name"])
    report = report.replace("[DEPARTMENT]", employee["departament"])   # your key is "departament", so it must match!
    report = report.replace("[COMPUTERS]", computers_text)
    report = report.replace("[TOTAL]", str(len(computer_lines)))
    return report


while True:
    menu_title()
    user_Selection = int(input("Enter your selection: "))
    match user_Selection:
        case 1:
            user_id = input("Enter your ID: ").upper()
            find_employee(user_id)
            find_asset_by_user_id(user_id)
        case 2:
            os.makedirs("./Output/readyToSend", exist_ok=True)
            for employee in employees_data:
                report = build_report(employee)
                file_name = employee["name"].replace(" ", "_")
                with open(f"./Output/readyToSend/letter_for_{file_name}.txt", mode="w") as completed_letter:
                    completed_letter.write(report)
                print(f"Saved letter for {employee['name']}")
        case 3:
            print("Exiting...")
            break
        case _:
            print("Invalid selection. Please try again.")

