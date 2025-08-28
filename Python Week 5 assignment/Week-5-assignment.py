# Mall Program - OOP Assignment
# Author: [Jerald Hinidia]
# Date: [28th August]
# Description: A simple program that represents a mall, its shops, and employees.

# ---------------------------
# Employee Class
# ---------------------------
class Employee:
    def __init__(self, name, role, salary):
        self.name = name
        self.role = role
        self.__salary = salary  # Salary is kept private

    def get_details(self):
        return f"{self.name} - {self.role}"

    def get_salary(self):
        # Salary can only be checked using this method
        return f"Salary of {self.name} is ${self.__salary}"


# ---------------------------
# Shop Class
# ---------------------------
class Shop:
    def __init__(self, name):
        self.name = name
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def list_employees(self):
        return [emp.get_details() for emp in self.employees]

    def open_shop(self):
        # This will be changed in child classes
        return f"{self.name} is now open!"


# ---------------------------
# Different Types of Shops
# ---------------------------
class ClothingShop(Shop):
    def open_shop(self):
        return f"{self.name} is open! 🛍️ Come check out the latest fashion!"


class FoodCourt(Shop):
    def open_shop(self):
        return f"{self.name} is open! 🍔 Fresh meals are ready to serve!"


class ElectronicsShop(Shop):
    def open_shop(self):
        return f"{self.name} is open! 📱 New gadgets are available!"


# ---------------------------
# Mall Class
# ---------------------------
class Mall:
    def __init__(self, name):
        self.name = name
        self.shops = []

    def add_shop(self, shop):
        self.shops.append(shop)

    def open_mall(self):
        print(f"Welcome to {self.name} Mall!")
        for shop in self.shops:
            print(shop.open_shop())


# ---------------------------
# Main Program (Demo)
# ---------------------------
if __name__ == "__main__":
    # Create employees
    emp1 = Employee("Alice", "Manager", 5000)
    emp2 = Employee("Bob", "Cashier", 2500)
    emp3 = Employee("Charlie", "Salesperson", 2000)

    # Create shops and add employees
    clothing = ClothingShop("Zara")
    clothing.add_employee(emp1)
    clothing.add_employee(emp3)

    food = FoodCourt("McDonald's")
    food.add_employee(emp2)

    electronics = ElectronicsShop("Apple Store")

    # Create a mall and add shops
    mall = Mall("Sunshine")
    mall.add_shop(clothing)
    mall.add_shop(food)
    mall.add_shop(electronics)

    # Show employee details
    print("---- Mall Shops and Employees ----")
    print(f"Employees at {clothing.name}: {clothing.list_employees()}")
    print(emp1.get_salary())  # Checking salary safely

    # Open the mall
    print("\n---- Mall Opening ----")
    mall.open_mall()

