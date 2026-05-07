#if statement
i = 23
if i > 0:
    print("It is positive")

i = -5
if i > 0:
    print("It is positive")


actual_cost = 100
sale_amount = 120
if (sale_amount > actual_cost):
    profit = sale_amount - actual_cost
    print("profit is: " , profit)
else:
    print("No profit")

num = int(input("Enter a number "))
if num < 15:
    print("The number is smaller than 15")
else:
    print("The number is more than 15")