def title():
    print("Prime Number Checker")
    print()
    
def count_factors(num):
    count = 0
    for i in range(1, num +1):
        if num % i == 0:
            count += 1
    return count

def factors(num):
    factors = []
    for i in range(1, num +1):
        if num % i == 0:
            factors.append(i)
    return factors

         
         


def prime_check(num):
    if num % 1 == 0 and num % num == 0 and count_factors(num) == 2:
        return True
    else:
        return False

def valid_integer(num):
    if num > 1 and num <= 5000:
        return True
    else:
        print("Enter a valid integer")

def main():
    title()
    while True:
        while True:
            user_num = int(input("Please enter an integer between 1 and 5000: "))
            if valid_integer(user_num) == True:
                break
            else:
                continue
        if prime_check(user_num) == True:
            print(f"{user_num} is a prime number")
        else:
            print(f"{user_num} is not a prime number")
            print(f"It has {count_factors(user_num)} factors.: {factors(user_num)}")
        print()
        user_cont = input("Try again? (y/n): ").lower()
        print()
        if user_cont == "y":
            continue
        else:
            break
    print("Bye!")
    
if __name__ == "__main__":
    main()