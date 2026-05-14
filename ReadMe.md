# 📊 Python Expense Tracker

A streamlined command-line tool designed for personal finance management. This application allows users to log expenses, track their budget, and analyze spending habits through a local CSV-based storage system.

## 🚀 Features

- **Categorized Logging:** Organize expenses into categories like Food, Home, Fun, Bills, and Misc.
- **Data Persistence:** Automatically saves all entries to `expense.csv`.
- **Monthly Budget Analysis:** Compare total spending against a preset budget of $2,000.
- **Dynamic Daily Budget:** Calculates your "Safe-to-Spend" daily limit based on the remaining days in the month.

## 🛠️ How to Run

1. **Clone this repository:**
   ```bash
   git clone [https://github.com/Kourosh-ui/python_Expense_tracker.git](https://github.com/Kourosh-ui/python_Expense_tracker.git)
   cd python_Expense_tracker

   📊 Example Output

🏹 Test Run Expense Tracker!
📥 Getting user expense
Enter expense name: Bread
Enter expense amount: 12
You've entered Bread, 12.0
Select a category: 
  1. 🍔 Food
  2. 🏠 Home
  3. 🤗 Fun
  4. 🧾 Bills
  5. ✨ Misc
Enter a category number [1 - 5]: 1
📁 Saving user expense:  <Expense: Bread, 🍔 Food, $12.00> to expense.csv
📃 Summarizing user expense:
Expenses by Catergory 💹: 
  🍔 Food:$57.00
💶 Total spent: $57.00
💰 Budget Remaining: $1943.00
👉 Budget Per Day: $114.29
