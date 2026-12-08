class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

    def __str__(self):
        return self.name + ", " + str(self.age)


class Employee(Person):
    def __init__(self, name, age, emp_id=None, salary=0):
        super().__init__(name, age)
        self.__emp_id = emp_id
        self.__salary = salary

    def get_id(self):
        return self.__emp_id

    def set_id(self, emp_id):
        self.__emp_id = emp_id

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary
        else:
            print("Invalid salary!")

    def display(self):
        super().display()
        print("Employee ID:", self.__emp_id)
        print("Salary:", self.__salary)

    def __str__(self):
        return self.name + " - " + str(self.__salary)

    def __eq__(self, other):
        return self.__salary == other.__salary

    def __lt__(self, other):
        return self.__salary < other.__salary

    def __gt__(self, other):
        return self.__salary > other.__salary

    def __del__(self):
        print("Employee object deleted.")


class Manager(Employee):
    def __init__(self, name, age, emp_id, salary, department):
        super().__init__(name, age, emp_id, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department:", self.department)


class Developer(Employee):
    def __init__(self, name, age, emp_id, salary, language):
        super().__init__(name, age, emp_id, salary)
        self.language = language

    def display(self):
        super().display()
        print("Programming Language:", self.language)


employees = {}
people = []


def create_person():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))

    p = Person(name, age)
    people.append(p)

    print("Person created with name:", name, "and age:", age)


def create_employee():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    emp_id = input("Enter Employee ID: ")

    if emp_id in employees:
        print("ID already exists!")
        return

    salary = float(input("Enter Salary: "))

    employees[emp_id] = Employee(name, age, emp_id, salary)

    print("Employee created with name:", name)
    print("Age:", age)
    print("ID:", emp_id)
    print("Salary:", salary)


def create_manager():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    emp_id = input("Enter Employee ID: ")

    if emp_id in employees:
        print("ID already exists!")
        return

    salary = float(input("Enter Salary: "))
    department = input("Enter Department: ")

    employees[emp_id] = Manager(name, age, emp_id, salary, department)

    print("Manager created with name:", name)
    print("Age:", age)
    print("ID:", emp_id)
    print("Salary:", salary)
    print("Department:", department)


def show_details():
    print("\nChoose details to show:")
    print("1. Person")
    print("2. Employee")
    print("3. Manager")

    choice = input("Enter your choice: ")

    if choice == "1":
        for p in people:
            p.display()

    elif choice == "2":
        for emp in employees.values():
            if type(emp) == Employee:
                emp.display()

    elif choice == "3":
        for emp in employees.values():
            if isinstance(emp, Manager):
                emp.display()

    else:
        print("Invalid choice!")


def compare_salary():
    id1 = input("Enter first employee ID: ")
    id2 = input("Enter second employee ID: ")

    if id1 not in employees or id2 not in employees:
        print("Employee not found!")
        return

    e1 = employees[id1]
    e2 = employees[id2]

    if e1 == e2:
        print("Both employees have same salary.")

    elif e1 < e2:
        print(e1.name, "has lower salary than", e2.name)

    else:
        print(e1.name, "has higher salary than", e2.name)


# checking inheritance
print("Manager is Employee:", issubclass(Manager, Employee))
print("Developer is Employee:", issubclass(Developer, Employee))


while True:
    print("\n--- Python OOP Project: Employee Management System ---")
    print("\nChoose an operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Compare Salaries")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        create_person()

    elif choice == "2":
        create_employee()

    elif choice == "3":
        create_manager()

    elif choice == "4":
        show_details()

    elif choice == "5":
        compare_salary()

    elif choice == "6":
        print("Exiting the system. All resources have been freed.")
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
