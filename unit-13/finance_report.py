import math

income = 500000
expenses = 185000
savings = income - expenses

total_amount = sum([income, expenses, savings])
highest_amount = max(income, expenses, savings)

square_root = math.sqrt(savings)

print("FINANCIAL REPORT")
print("-------------------------")
print(f"Total Income: N{income:,}")
print(f"Total Expenses: N{expenses:,}")
print(f"Total Savings: N{savings:,}")
print(f"Highest Amount: N{highest_amount:,}")
print(f"Total of All Values: N{total_amount:,}")
print(f"Square Root of Savings: {square_root:.2f}")


