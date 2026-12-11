
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
import csv
import os

# Main Window
root = tk.Tk()
root.title("Personal Expense Tracker")
root.geometry("1000x650")
root.configure(bg="#F4F6F8")

# Colors
BG_COLOR = "#F4F6F8"
SIDEBAR_COLOR = "#24352F"
GREEN = "#3D8065"
WHITE = "#FFFFFF"
TEXT_COLOR = "#26352F"

# Sidebar
sidebar = tk.Frame(root, bg=SIDEBAR_COLOR, width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

logo = tk.Label(
    sidebar,
    text="MY FINANCE",
    font=("Arial", 17, "bold"),
    bg=SIDEBAR_COLOR,
    fg=WHITE
)
logo.pack(pady=(35, 45))

# Main Content
main_frame = tk.Frame(root, bg=BG_COLOR)
main_frame.pack(
    side="left",
    fill="both",
    expand=True,
    padx=30,
    pady=25
)

# Page Title
title = tk.Label(
    main_frame,
    text="Financial Dashboard",
    font=("Arial", 23, "bold"),
    bg=BG_COLOR,
    fg=TEXT_COLOR
)
title.pack(anchor="w", pady=(5, 25))


# Summary Cards
cards_frame = tk.Frame(main_frame, bg=BG_COLOR)
cards_frame.pack(fill="x")

def create_card(parent, title, amount, color):
    card = tk.Frame(
        parent,
        bg=WHITE,
        padx=18,
        pady=20,
        highlightbackground="#E1E7E3",
        highlightthickness=1
    )

    card.pack(
        side="left",
        fill="both",
        expand=True,
        padx=7
    )

    tk.Label(
        card,
        text=title,
        font=("Arial", 11),
        bg=WHITE,
        fg="#718078"
    ).pack(anchor="w")

    amount_label = tk.Label(
        card,
        text=amount,
        font=("Arial", 17, "bold"),
        bg=WHITE,
        fg=color
    )

    amount_label.pack(anchor="w", pady=(12, 0))

    return amount_label
    card.pack(
        side="left",
        fill="both",
        expand=True,
        padx=7
    )

    tk.Label(
        card,
        text=title,
        font=("Arial", 11),
        bg=WHITE,
        fg="#718078"
    ).pack(anchor="w")

    tk.Label(
        card,
        text=amount,
        font=("Arial", 17, "bold"),
        bg=WHITE,
        fg=color
    ).pack(anchor="w", pady=(12, 0))

    return card


income_value_label = create_card(
    cards_frame,
    "Total Income",
    "0 تومان",
    GREEN
)

expense_value_label = create_card(
    cards_frame,
    "Total Expenses",
    "0 تومان",
    "#D66B6B"
)

balance_value_label = create_card(
    cards_frame,
    "Balance",
    "0 تومان",
    TEXT_COLOR
)
# Financial Data
total_income = 0
total_expenses = 0

transactions = []

FILE_NAME = "transactions.csv"

# Save Data to CSV
def save_to_csv():

    with open(FILE_NAME, "w", newline="", encoding="utf-8-sig") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "date",
                "type",
                "category",
                "amount",
                "description"
            ]
        )

        writer.writeheader()
        writer.writerows(transactions)

        # Load Data from CSV
def load_from_csv():

    global total_income, total_expenses

    if not os.path.exists(FILE_NAME):
        return

    with open(FILE_NAME, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.DictReader(file)

        for row in reader:

            transactions.append(row)

            amount = int(row["amount"])

            if row["type"] == "Income":
                total_income += amount
            else:
                total_expenses += amount

            display_transaction(row)

    income_value_label.config(
        text=f"{total_income:,} تومان"
    )

    expense_value_label.config(
        text=f"{total_expenses:,} تومان"
    )

    balance_value_label.config(
        text=f"{total_income - total_expenses:,} تومان"
    )
            
def display_transaction(transaction):

    table.insert(
        "",
        "end",
        values=(
            transaction["date"],
            transaction["category"],
            transaction["type"],
            transaction["description"],
            f"{int(transaction['amount']):,}"
        )
    )
# Save Transaction Function

# Save Transaction Function
def save_transaction(form, transaction_type, category, amount_text, description):

    global total_income, total_expenses

    category = category.strip()
    description = description.strip()
    amount_text = amount_text.replace(",", "").strip()

    # Check Empty Fields
    if not category or not amount_text:
        messagebox.showwarning(
            "Missing Information",
            "Please enter category and amount."
        )
        return

    # Check Amount
    try:
        amount = int(amount_text)
    except ValueError:
        messagebox.showerror(
            "Invalid Amount",
            "Please enter a valid number."
        )
        return

    if amount <= 0:
        messagebox.showerror(
            "Invalid Amount",
            "Amount must be greater than zero."
        )
        return

    # Get Date
    transaction_date = date.today().strftime("%Y-%m-%d")

    # Update Totals
    if transaction_type == "Income":
        total_income += amount
    else:
        total_expenses += amount

    # Create Transaction
    transaction = {
        "date": transaction_date,
        "type": transaction_type,
        "category": category,
        "amount": amount,
        "description": description
    }

    transactions.append(transaction)

    # Save to CSV
    save_to_csv()

    # Add to Table
    display_transaction(transaction)

    # Update Dashboard
    income_value_label.config(
        text=f"{total_income:,} تومان"
    )

    expense_value_label.config(
        text=f"{total_expenses:,} تومان"
    )

    balance_value_label.config(
        text=f"{total_income - total_expenses:,} تومان"
    )

    messagebox.showinfo(
        "Success",
        "Transaction saved successfully!"
    )

    form.destroy()


# Delete Selected Transaction
def delete_transaction():

    global total_income, total_expenses

    selected = table.selection()

    if not selected:
        messagebox.showwarning(
            "No Selection",
            "Please select a transaction first."
        )
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this transaction?"
    )

    if not confirm:
        return

    item = selected[0]
    index = table.index(item)

    transactions.pop(index)
    table.delete(item)

    # Recalculate Totals
    total_income = 0
    total_expenses = 0

    for transaction in transactions:
        amount = int(transaction["amount"])

        if transaction["type"] == "Income":
            total_income += amount
        else:
            total_expenses += amount

    # Update Dashboard
    income_value_label.config(
        text=f"{total_income:,} تومان"
    )

    expense_value_label.config(
        text=f"{total_expenses:,} تومان"
    )

    balance_value_label.config(
        text=f"{total_income - total_expenses:,} تومان"
    )

    # Update CSV
    save_to_csv()

    messagebox.showinfo(
        "Success",
        "Transaction deleted successfully."
    )

    
# Transactions Section
section_title = tk.Label(
    main_frame,
    text="Recent Transactions",
    font=("Arial", 16, "bold"),
    bg=BG_COLOR,
    fg=TEXT_COLOR
)

section_title.pack(
    anchor="w",
    pady=(35, 15)
)
# Open Transaction Form
def open_transaction_form():

    form = tk.Toplevel(root)
    form.title("Add Transaction")
    form.geometry("400x450")
    form.configure(bg=BG_COLOR)
    form.resizable(False, False)

    # Form Title
    tk.Label(
        form,
        text="Add New Transaction",
        font=("Arial", 17, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    ).pack(pady=25)

    # Transaction Type
    tk.Label(
        form,
        text="Transaction Type",
        bg=BG_COLOR,
        font=("Arial", 10)
    ).pack(anchor="w", padx=35)

    transaction_type = tk.StringVar(value="Expense")

    type_menu = ttk.Combobox(
        form,
        textvariable=transaction_type,
        values=["Income", "Expense"],
        state="readonly"
    )
    type_menu.pack(fill="x", padx=35, pady=8)

    # Category
    tk.Label(
        form,
        text="Category",
        bg=BG_COLOR,
        font=("Arial", 10)
    ).pack(anchor="w", padx=35)

    category_entry = tk.Entry(form, font=("Arial", 11))
    category_entry.pack(fill="x", padx=35, pady=8)

    # Amount
    tk.Label(
        form,
        text="Amount (Toman)",
        bg=BG_COLOR,
        font=("Arial", 10)
    ).pack(anchor="w", padx=35)

    amount_entry = tk.Entry(form, font=("Arial", 11))
    amount_entry.pack(fill="x", padx=35, pady=8)

    # Description
    tk.Label(
        form,
        text="Description",
        bg=BG_COLOR,
        font=("Arial", 10)
    ).pack(anchor="w", padx=35)

    description_entry = tk.Entry(form, font=("Arial", 11))
    description_entry.pack(fill="x", padx=35, pady=8)

    # Save Button
    tk.Button(
        form,
        text="Save Transaction",
        font=("Arial", 11, "bold"),
        bg=GREEN,
        fg=WHITE,
        relief="flat",
        cursor="hand2",
        command=lambda: save_transaction(
            form,
            transaction_type.get(),
            category_entry.get(),
            amount_entry.get(),
            description_entry.get()
        )
    ).pack(pady=20)

# Add Transaction Button
add_button = tk.Button(
    main_frame,
    text="+ Add Transaction",
    font=("Arial", 11, "bold"),
    bg=GREEN,
    fg=WHITE,
    command=open_transaction_form,
    activebackground="#326B55",
    activeforeground=WHITE,
    relief="flat",
    padx=18,
    pady=10,
    cursor="hand2"
)

add_button.pack(anchor="e", pady=(0, 15))

# Transactions Table
columns = ("date", "category", "type", "description", "amount")

table = ttk.Treeview(
    main_frame,
    columns=columns,
    show="headings",
    height=10
)

table.heading("date", text="Date")
table.heading("category", text="Category")
table.heading("type", text="Type")
table.heading("description", text="Description")
table.heading("amount", text="Amount (Toman)")

table.column("date", width=110)
table.column("category", width=130)
table.column("type", width=100)
table.column("description", width=180)
table.column("amount", width=150)

table.pack(
    fill="both",
    expand=True
)

# Delete Button
delete_button = tk.Button(
    main_frame,
    text="Delete Selected Transaction",
    font=("Arial", 10, "bold"),
    bg="#D66B6B",
    fg="white",
    relief="flat",
    padx=15,
    pady=9,
    cursor="hand2",
    command=delete_transaction
)

delete_button.pack(anchor="e", pady=12)

# Run Application
load_from_csv()

root.mainloop()
