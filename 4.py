import random
import sys

ITEMS_FILENAME = "wizard_all_items.txt"
INVENTORY_FILENAME = "wizard_inventory.txt"

def menu():
    print("The Wizard Inventory program\n")
    print("COMMAND MENU")
    print("walk - Walk down the path")
    print("show - Show all items")
    print("drop - Drop an item")
    print("exit - Exit program\n")

def read_items():
    try:
        with open(ITEMS_FILENAME) as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print("Could not find items file.")
        print("Exiting program. Bye!")
        sys.exit()
    except Exception as e:
        print(f"Error reading items file: {type(e).__name__}: {e}")
        print("Exiting program. Bye!")
        sys.exit()

def read_inventory():
    try:
        with open(INVENTORY_FILENAME) as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print("Could not find inventory file!")
        print("Wizard is starting with no inventory.\n")
        return []
    except Exception as e:
        print(f"Error reading inventory file: {type(e).__name__}: {e}")
        print("Exiting program. Bye!")
        sys.exit()

def write_inventory(inventory):
    try:
        with open(INVENTORY_FILENAME, "w") as file:
            for item in inventory:
                file.write(f"{item}\n")
    except Exception as e:
        print(f"Error writing inventory file: {type(e).__name__}: {e}")
        print("Exiting program. Bye!")
        sys.exit()

def walk(all_items, inventory):
    available = [item for item in all_items if item not in inventory]
    if not available:
        print("There are no more items to find.")
        return

    item = random.choice(available)
    print(f"While walking down a path, you see {item}.")
    user_choice = input("Do you want to grab it? (y/n): ").strip().lower()
    if user_choice == "y":
        if len(inventory) >= 4:
            print("You can't carry any more items. Drop something first.")
        else:
            inventory.append(item)
            write_inventory(inventory)
            print(f"You picked up {item}.")

def show(inventory):
    if not inventory:
        print("There are no items in your inventory.")
    else:
        for i, item in enumerate(inventory, start=1):
            print(f"{i}. {item}")

def drop(inventory):
    try:
        user_choice = int(input("Number: "))
    except ValueError:
        print("Invalid item number.")
        return

    if user_choice < 1 or user_choice > len(inventory):
        print("Invalid item number.")
    else:
        item = inventory.pop(user_choice - 1)
        write_inventory(inventory)
        print(f"You dropped {item}.")

def main():
    menu()
    all_items = read_items()
    inventory = read_inventory()

    try:
        while True:
            user_command = input("Command: ").strip().lower()
            if user_command == "walk":
                walk(all_items, inventory)
            elif user_command == "show":
                show(inventory)
            elif user_command == "drop":
                drop(inventory)
            elif user_command == "exit":
                break
            else:
                print("Not a valid command. Please try again.")
            print()
        print("Bye!")
    except (KeyboardInterrupt, EOFError):
        print("\nExiting program. Bye!")
    except Exception as e:
        print(f"Unexpected error: {type(e).__name__}: {e}")
        print("Exiting program. Bye!")

if __name__ == "__main__":
    main()
