import csv
import os

filename = "expenses.csv"
categories = ["Food", "Transport", "Entertainment", "Bills", "Misc"]

# Create CSV if it doesn't exist
if not os.path.exists(filename):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Expense", "Amount", "Category"])

while True:
    expense = input("Enter expense name (or 'q' to quit): ").strip()
    if expense.lower() == 'q':
        break
    
    try:
        amount = float(input("Enter amount: ").strip())
    except ValueError:
        print("Enter a valid number!")
        continue
    
    # Show category options
    print("Choose category:")
    for i, cat in enumerate(categories, 1):
        print(f"{i}. {cat}")
    cat_choice = input("Enter number of category: ").strip()
    if not cat_choice.isdigit() or not (1 <= int(cat_choice) <= len(categories)):
        print("Invalid choice! Defaulting to Misc.")
        category = "Misc"
    else:
        category = categories[int(cat_choice)-1]
    
    # Save to CSV
    with open(filename, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([expense, amount, category])
    
    print(f"Added: {expense} | {amount:.2f} | {category}\n")

# Display all expenses and total
print("\nAll expenses:")
all_expenses = []
with open(filename, "r") as f:
    reader = csv.reader(f)
    next(reader)  # skip header
    for row in reader:
        all_expenses.append(row)

total = sum(float(row[1]) for row in all_expenses)
for row in all_expenses:
    print(f"{row[0]} | {row[1]} | {row[2]}")

print(f"\nTotal spent: {total:.2f}")
