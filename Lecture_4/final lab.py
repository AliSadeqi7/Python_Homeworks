
import math



class InvalidAmountError(Exception):
    pass


class InsufficientFundsError(Exception):
    pass

class Account:

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):

        if not math.isfinite(amount) or amount <= 0:
            raise InvalidAmountError("Amount must be greater than zero.")

        self.balance += amount

        return f"Successfully deposited ${amount:.2f}"

    def withdraw(self, amount):

        if not math.isfinite(amount) or amount <= 0:
            raise InvalidAmountError("Amount must be greater than zero.")

        if amount > self.balance:
            raise InsufficientFundsError("Not enough balance.")

        self.balance -= amount

        return f"Successfully withdrawn ${amount:.2f}"


# 3. Validate Numeric Input
def get_amount():

    while True:
        try:
            amount = float(input("Enter amount: "))

        except ValueError:
            print("Error: Please enter a valid number.")

        else:
            return amount



def save_transaction(record):

    try:
        with open("transactions.txt", "a", encoding="utf-8") as file:
            file.write(record + "\n")

    except OSError as error:
        print("File Error:", error)

    else:
        print("Transaction saved successfully.")

    finally:
        print("Transaction log operation finished.")



def main():

    account = Account("Student", 1000)

    print("===== BANKING TRANSACTION SIMULATOR =====")

    try:
        while True:

            print("\n1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Exit")

            try:
                choice = int(input("Choose an option: "))

            except ValueError:
                print("Error: Enter a valid menu number.")
                continue

            else:

                if choice == 1:

                    amount = get_amount()

                    try:
                        message = account.deposit(amount)

                    except InvalidAmountError as error:
                        print("Error:", error)

                    else:
                        print(message)
                        save_transaction(
                            f"Deposit: ${amount:.2f}"
                        )

                elif choice == 2:

                    amount = get_amount()

                    try:
                        message = account.withdraw(amount)

                    except InvalidAmountError as error:
                        print("Error:", error)

                    except InsufficientFundsError as error:
                        print("Error:", error)

                    else:
                        print(message)
                        save_transaction(
                            f"Withdrawal: ${amount:.2f}"
                        )

                elif choice == 3:

                    print(f"Current Balance: ${account.balance:.2f}")

                elif choice == 4:

                    print("Thank you for using our banking system.")
                    break

                else:
                    print("Unsupported menu option!")

    finally:
        print("Banking session ended.")
if __name__ == "__main__":
    main()
