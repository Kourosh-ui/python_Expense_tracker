from Expense import Expense
from datetime import date
import calendar

def main():
    print(f"🏹 Test Run Expense Tracker!")
    expense_file_path = "expense.csv"
    budget = 2000
    #objectives

    #get user to input expense

    exp = get_user_expense()
    
    #write the expense in a file

    save_expense_to_file(exp, expense_file_path)

    #read and summarize the file containing expenses

    summarize_expense(expense_file_path, budget)
    

def get_user_expense():
    print(f"📥 Getting user expense")
    expense_name = input("Enter expense name: ")
    expense_amount = float(input("Enter expense amount: "))
    print(f"You've entered {expense_name}, {expense_amount}")
    
    expense_categories = [
        "🍔 Food",
        "🏠 Home",
        "🤗 Fun",
        "🧾 Bills",
        "✨ Misc",
    ]
    
    while True:
        print("Select a category: ")
        for i, category_name in enumerate(expense_categories):
            print(f"  {i+1}. {category_name}")
        index_range = f"[1 - {len(expense_categories)}]"
        selected_index = int(input(f"Enter a category number {index_range}: ")) - 1

        if selected_index in range(len(expense_categories)):
            selected_category = expense_categories[selected_index]
            new_expense = Expense(name = expense_name, category = selected_category, amount= expense_amount )
            return new_expense
        else:
            print("Invalid category. Please try again!")

            

def save_expense_to_file(expense: Expense, expense_file_path):
    print(f"📁 Saving user expense:  {expense} to {expense_file_path}")
    with open(expense_file_path, "a", encoding="utf-8") as f:
        f.write(f"{expense.name},{expense.category},{expense.amount}\n")
    
def summarize_expense(expense_file_path, budget):
    print(f"📃 Summarizing user expense:")
    expenses : list[Expense] = []
    with open(expense_file_path,"r", encoding="utf-8") as f:
        lines = f.readlines()
        for line in lines:
            expense_name, expense_category, expense_amount = line.strip().split(",")
            line_expense = Expense(
                name= expense_name, category= expense_category, amount= float(expense_amount)
            )
            expenses.append(line_expense)

  
    amount_by_category = {}
    for exp in expenses:
        key = exp.category
        if key in amount_by_category:
            amount_by_category[key] += exp.amount
        else:
            amount_by_category[key] = exp.amount

    print("Expenses by Catergory 💹: ")
    for key, amount in amount_by_category.items():
        print(f"  {key}:${amount:.2f}")

    total_spent = sum([x.amount for x in expenses])
    print(f"💶 Total spent: {red(f'${total_spent:.2f}')}")

    remaining_budget = budget - total_spent
    print(f"💰 Budget Remaining: ${remaining_budget:.2f}")
    today = date.today()

    last_day = calendar.monthrange(today.year, today.month)[1]
    remaining_days = last_day - today.day

    daily_budget = remaining_budget/remaining_days
    print(f"👉 Budget Per Day: {green(f'${daily_budget:.2f}')}")


def red(text: str) -> str:
    return f"\033[91m{text}\033[0m"


def green(text: str) -> str:
    return f"\033[92m{text}\033[0m"

     
if __name__ == "__main__":
    main()