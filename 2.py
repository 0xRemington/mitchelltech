import numpy as n

print(f"The quarterly sales program\n")
sales = []
for i in range(4):
    user_input = float(input(f"Enter sales for Q{i + 1}: "))
    sales.append(user_input)
print()
print(f"Total: {round(sum(sales), 2)}")
print(f"Average Quarter: {round(n.average(sales),2)}")
print(f"Lowest Quarter: {round(n.min(sales), 2)}")
print(f"Highest Quarter: {round(n.max(sales), 2)}")