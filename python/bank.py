class Bank:
    def __init__(self):
        user_details = [
            {"username": "mani", "password": "m"},
            {"username": "priya", "password": "p"}
        ]

        while True:
            user_name = input("Please enter your user_name: ")
            password = input("Please enter your password: ")

            if any(user_name == u["username"] and password == u["password"] for u in user_details):
                print("Login successful ✅")
                break
            else:
                print("Invalid login ❌")

        self.balance = 0

        while True:
            print("\nHello,", user_name)
            print("Welcome to Welvision Bank")
            print("1. Deposit\n2. Withdraw\n3. Transfer\n4. Check Balance\n5. Exit")

            ch = int(input("Enter your choice: "))

            if ch == 1:
                self.deposit()

            elif ch == 2:
                self.withdraw()

            elif ch == 3:
                self.transfer()

            elif ch == 4:
                self.check_balance()

            elif ch == 5:
                print("Thank you for using ATM ❤️")
                break

            else:
                print("Invalid choice")

    def deposit(self):
        amount = int(input("Enter deposit amount: "))
        self.balance += amount
        print("Balance:", self.balance)

    def withdraw(self):
        amount = int(input("Enter withdraw amount: "))
        if amount <= self.balance:
            self.balance -= amount
            print("Balance:", self.balance)
        else:
            print("Insufficient balance")

    def transfer(self):
        acc = input("Enter recipient account: ")
        amount = int(input("Enter transfer amount: "))
        if amount <= self.balance:
            self.balance -= amount
            print("Transfer successful")
            print("Balance:", self.balance)
        else:
            print("Insufficient balance")

    def check_balance(self):
        print("Balance:", self.balance)


#Bank()