
import sqlite3

conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    balance REAL NOT NULL CHECK(balance >= 0)
)
""")

cursor.executemany("""
INSERT OR IGNORE INTO accounts (id, name, balance)
VALUES (?, ?, ?)
""", [
    (1, "Ahmad", 1000),
    (2, "Ali", 500)
])

conn.commit()


# Function to display balances
def show_balances(message):
    print("\n", message)

    cursor.execute("SELECT * FROM accounts")

    for account in cursor.fetchall():
        print(account)


# 4. Transfer function
def transfer(from_id, to_id, amount):

    try:
        # Validate transfer amount
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if from_id == to_id:
            raise ValueError("Source and destination must be different.")

        # Start transaction
        conn.execute("BEGIN")

        # Check source account
        cursor.execute(
            "SELECT balance FROM accounts WHERE id = ?",
            (from_id,)
        )
        source = cursor.fetchone()

        # Check destination account
        cursor.execute(
            "SELECT balance FROM accounts WHERE id = ?",
            (to_id,)
        )
        destination = cursor.fetchone()

        if source is None or destination is None:
            raise ValueError("Account not found.")

        if source[0] < amount:
            raise ValueError("Insufficient balance.")

        # Subtract from source account
        cursor.execute("""
            UPDATE accounts
            SET balance = balance - ?
            WHERE id = ?
        """, (amount, from_id))

        # Add to destination account
        cursor.execute("""
            UPDATE accounts
            SET balance = balance + ?
            WHERE id = ?
        """, (amount, to_id))

        # Commit both operations
        conn.commit()

        print("\nTransfer successful!")

    except (ValueError, sqlite3.Error) as error:
        # Cancel all changes
        conn.rollback()

        print("\nTransfer failed:", error)


# 5. Display balances before transfer
show_balances("Balances BEFORE transfer:")

# 6. Transfer 200 from Ahmad to Ali
transfer(1, 2, 200)

# 7. Display balances after transfer
show_balances("Balances AFTER transfer:")

# 8. Close connection
conn.close()
