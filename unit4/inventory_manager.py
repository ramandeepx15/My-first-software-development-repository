# Unit 4 - Consolidate Task 1: Simple inventory management system

import csv
import os

FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inventory.csv")


def load_inventory():
    inventory = {}
    if not os.path.exists(FILE_NAME):
        return inventory
    with open(FILE_NAME, "r", newline="") as file:
        for row in csv.DictReader(file):
            inventory[row["name"]] = {
                "quantity": int(row["quantity"]),
                "price": float(row["price"]),
            }
    return inventory


def save_inventory(inventory):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "quantity", "price"])
        for name, details in inventory.items():
            writer.writerow([name, details["quantity"], details["price"]])


def get_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value
            print("Please enter 0 or more.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Please enter 0 or more.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def find_product(inventory):
    name = input("Enter the product name: ").strip().title()
    if name in inventory:
        return name
    print(f"'{name}' is not in the inventory.")
    return None


def display_inventory(inventory):
    if not inventory:
        print("The inventory is empty.")
        return

    print(f"\n{'Product':<15}{'Quantity':>10}{'Price':>10}{'Value':>12}  In stock")
    print("-" * 57)
    total_value = 0.0
    for name, details in inventory.items():
        value = details["quantity"] * details["price"]
        total_value += value
        in_stock = details["quantity"] > 0
        print(f"{name:<15}{details['quantity']:>10}{details['price']:>10.2f}{value:>12.2f}  {in_stock}")
    print("-" * 57)
    print(f"Total inventory value: {total_value:.2f}")


def add_product(inventory):
    name = input("Enter the product name: ").strip().title()
    if not name:
        print("Product name cannot be empty.")
        return
    if name in inventory:
        print(f"'{name}' already exists. Use the update options instead.")
        return
    quantity = get_int("Enter the quantity: ")
    price = get_float("Enter the price: ")
    inventory[name] = {"quantity": quantity, "price": price}
    save_inventory(inventory)
    print(f"'{name}' added.")


def update_quantity(inventory):
    name = find_product(inventory)
    if name:
        inventory[name]["quantity"] = get_int("Enter the new quantity: ")
        save_inventory(inventory)
        print(f"Quantity of '{name}' updated.")


def update_price(inventory):
    name = find_product(inventory)
    if name:
        inventory[name]["price"] = get_float("Enter the new price: ")
        save_inventory(inventory)
        print(f"Price of '{name}' updated.")


def remove_product(inventory):
    name = find_product(inventory)
    if name:
        del inventory[name]
        save_inventory(inventory)
        print(f"'{name}' removed.")


def main():
    inventory = load_inventory()
    options = {
        "1": ("View inventory", display_inventory),
        "2": ("Add a product", add_product),
        "3": ("Update quantity", update_quantity),
        "4": ("Update price", update_price),
        "5": ("Remove a product", remove_product),
    }

    while True:
        print("\n--- Inventory Management System ---")
        for key, (label, _) in options.items():
            print(f"{key}. {label}")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()
        if choice == "6":
            print("Inventory saved. Goodbye!")
            break
        elif choice in options:
            options[choice][1](inventory)
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


main()
