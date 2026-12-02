def main():
    print("INPUT\n")

    while True:
        try:
            user_cost = float(input("Cost of meal: "))
            if user_cost <= 0:
                print("Must be greater than 0. Please try again.")
            else:
                break
        except ValueError:
            print("Must be a valid decimal number. Please try again.")

    while True:
        try:
            user_tip = int(input("Tip percent: "))
            if user_tip <= 0:
                print("Must be greater than 0. Please try again.")
            else:
                break
        except ValueError:
            print("Must be a valid integer. Please try again.")

    tip_amount = user_cost * (user_tip / 100)
    total_amount = user_cost + tip_amount

    print("\nOUTPUT")
    print(f"Cost of meal: {user_cost:.2f}")
    print(f"Tip percent: {user_tip}%")
    print(f"Tip amount: {tip_amount:.2f}")
    print(f"Total amount: {total_amount:.2f}")


if __name__ == "__main__":
    main()
