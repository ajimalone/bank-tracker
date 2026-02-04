import pandas as pd
import os
import tkinter as tk
from tkinter import simpledialog, messagebox

FILE_NAME = 'bank_statement.csv'


class BankApp:
    def __init__(self, root):
        self.root = root
        self.root.title("My Bank Tracker")
        self.root.geometry("300x250")

        # Load data immediately
        self.df = self.load_data()

        # --- THE BUTTONS ---
        # We create buttons and tell them which function to run when clicked

        # Label to show current balance
        self.balance_label = tk.Label(
            root, text="Loading...", font=("Arial", 14, "bold"))
        self.balance_label.pack(pady=20)
        self.update_balance_display()

        btn_deposit = tk.Button(
            root, text="Deposit Money", width=20, command=self.deposit)
        btn_deposit.pack(pady=5)

        btn_withdraw = tk.Button(
            root, text="Withdraw Money", width=20, command=self.withdraw)
        btn_withdraw.pack(pady=5)

        btn_view = tk.Button(root, text="View Statement",
                             width=20, command=self.view_statement)
        btn_view.pack(pady=5)

        btn_exit = tk.Button(root, text="Exit", width=20,
                             command=self.save_and_exit)
        btn_exit.pack(pady=20)

    def load_data(self):
        if os.path.exists(FILE_NAME):
            return pd.read_csv(FILE_NAME)
        else:
            return pd.DataFrame(columns=['Date', 'Type', 'Description', 'Amount'])

    def get_balance(self):
        if self.df.empty:
            return 0.0
        total_deposits = self.df[self.df['Type'] == 'Deposit']['Amount'].sum()
        total_withdrawals = self.df[self.df['Type']
                                    == 'Withdraw']['Amount'].sum()
        return total_deposits - total_withdrawals

    def update_balance_display(self):
        # Updates the big text at the top
        bal = self.get_balance()
        self.balance_label.config(text=f"Balance: ₱{bal:,.2f}")

    def deposit(self):
        # POP UP 1: Ask for Amount
        amount = simpledialog.askfloat("Deposit", "How much to deposit?")
        if amount:
            # POP UP 2: Ask for Description
            desc = simpledialog.askstring(
                "Deposit", "Description (e.g. Salary):")

            # Save to DataFrame
            self.add_transaction("Deposit", desc, amount)
            messagebox.showinfo("Success", f"Deposited ₱{amount:,.2f}")

    def withdraw(self):
        current_bal = self.get_balance()
        amount = simpledialog.askfloat("Withdraw", "How much to withdraw?")

        if amount:
            if amount > current_bal:
                messagebox.showerror("Error", "Insufficient Funds!")
            else:
                desc = simpledialog.askstring(
                    "Withdraw", "Description (e.g. Rent):")
                self.add_transaction("Withdraw", desc, amount)
                messagebox.showinfo("Success", f"Withdrew ₱{amount:,.2f}")

    def add_transaction(self, t_type, desc, amount):
        # Get today's date automatically
        date = pd.Timestamp.now().strftime('%m-%d-%Y')

        new_row = pd.DataFrame(
            [{'Date': date, 'Type': t_type, 'Description': desc, 'Amount': amount}])

        if self.df.empty:
            self.df = new_row
        else:
            self.df = pd.concat([self.df, new_row], ignore_index=True)

        self.update_balance_display()

    def view_statement(self):
        if self.df.empty:
            messagebox.showinfo("Statement", "No transactions yet.")
        else:
            # Convert the dataframe to a string so we can show it in a popup
            statement_text = self.df.to_string(index=False)
            messagebox.showinfo("Statement", statement_text)

    def save_and_exit(self):
        self.df.to_csv(FILE_NAME, index=False)
        self.root.destroy()


# --- RUNNING THE APP ---
if __name__ == "__main__":
    root = tk.Tk()
    app = BankApp(root)
    root.mainloop()
