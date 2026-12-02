import csv
import sys

def menu():
    print("Monthly Sales program\n")
    print("COMMAND MENU")
    print("monthly - View monthly sales")
    print("yearly  - View yearly summary")
    print("edit    - Edit sales for a month")
    print("exit    - Exit program\n")

def read_sales():
    try:
        with open("monthly_sales.csv", "r", newline="") as file:
            return list(csv.reader(file))
    except FileNotFoundError:
        print("Could not find monthly_sales.csv file.")
        print("Exiting program. Bye!")
        sys.exit()

def monthly(sales):
    for line in sales:
        print(f"{line[0]} - {line[1]}")

def yearly(sales):
    total = 0
    counter = 0
    for line in sales:
        try:
            total += int(line[1])
        except ValueError:
            print(f"Using sales amount of 0 for {line[0]}.")
        counter += 1
    print(f"Yearly total:     {total}")
    print(f"Monthly average:  {round(total / counter, 2)}")

def edit(sales):
    user_month = input("Three-letter Month: ").capitalize()

    for row in sales:
        if row[0] == user_month:
            user_sales = input("Sales Amount: ")
            row[1] = user_sales
            with open("monthly_sales.csv", "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(sales)
            print(f"Sales amount for {user_month} was modified.")
            return

    print("Invalid three-letter month.")

def main():
    menu()
    sales = read_sales()
    while True:
        user_input = input("Command: ")
        if user_input == "monthly":
            monthly(sales)
        elif user_input == "yearly":
            yearly(sales)
        elif user_input == "edit":
            edit(sales)
        elif user_input == "exit":
            break
        else:
            print("Not a valid command. Please try again.")
        print()
    print("Bye!")

if __name__ == "__main__":
    main()
