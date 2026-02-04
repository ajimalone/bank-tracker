import pandas as pd
import os

FILE_NAME = 'bank_statement.csv'


def load_data():
    if os.path.exists(FILE_NAME):
        return pd.read_csv(FILE_NAME)
    else:
        # We need a 'Type' column now to know if it's Money In or Out
        return pd.DataFrame(columns=['Date', 'Type', 'Description', 'Amount'])


def main():
    df = load_data()

    while True:
        # Calculate current balance dynamically
        # Logic: (Total Deposits) - (Total Withdrawals)
        if not df.empty:
            total_deposits = df[df['Type'] == 'Deposit']['Amount'].sum()
            total_withdrawals = df[df['Type'] == 'Withdraw']['Amount'].sum()
            current_balance = total_deposits - total_withdrawals
        else:
            current_balance = 0.0

        print(f"\n--- BANK TRACKER (Balance:  ₱{current_balance:.2f}) ---")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. View Full Statement")
        print("4. Exit")

        choice = input("Choice: ")

        if choice == '1' or choice == '2':
            t_type = "Deposit" if choice == '1' else "Withdraw"

            date = pd.Timestamp.now().strftime('%m-%d-%Y')pip install pyinstaller
            desc = input("Description (e.g., Allowance): ")
            try:
                amt = float(input("Amount: "))

                # Validation: Can't withdraw more than you have!
                if t_type == "Withdraw" and amt > current_balance:
                    print(
                        f"ERROR: Insufficient funds! You only have ${current_balance:.2f}")
                    continue

                new_row = pd.DataFrame(
                    [{'Date': date, 'Type': t_type, 'Description': desc, 'Amount': amt}])

                if df.empty:
                    df = new_row
                else:
                    df = pd.concat([df, new_row], ignore_index=True)

                print(f"Success! {t_type} recorded.")

            except ValueError:
                print("Invalid amount entered.")

        elif choice == '3':
            if not df.empty:
                print("\n--- ACCOUNT STATEMENT ---")
                # Pandas Trick: Let's show the data nicely
                print(df)
                print("-" * 30)
                print(f"ENDING BALANCE:  ₱{current_balance:.2f}")
            else:
                print("No transactions yet.")

        elif choice == '4':
            df.to_csv(FILE_NAME, index=False)
            print("Data saved. Goodbye!")
            break


if __name__ == "__main__":
    main()
