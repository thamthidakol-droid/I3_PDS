class BankCustomer:
    def init(self, name, customer_id, balance):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.name = name
        self.__customer_id = customer_id
        self.__balance = balance

    # Getter methods
    def get_name(self):
        return self.__name

    def get_customer_id(self):
        return self.__customer_id

    def get_balance(self):
        return self.__balance

    # Deposit money
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        print(f"Deposit: {amount}")
        print(f"New Balance: {self.__balance}")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient balance.")
        self.__balance -= amount
        print(f"Withdraw: {amount}")
        print(f"Remaining Balance: {self.__balance}")

    # Transfer money to another customer
    def transfer(self, other, amount):
        if other == self:
            raise ValueError("Cannot transfer to the same account.")
        if amount <= 0:
            raise ValueError("Transfer amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient balance.")
        self.__balance -= amount
        other.__balance += amount
        print(f"Transfer: {amount}")
        print(f"Remaining Balance: {self.__balance}")

    def __str(self):
        return (
            f"Customer: {self.__name}\n"
            f"Customer ID: {self.__customer_id}\n"
            f"Balance: {self.__balance}"
        )


# Create three customer objects
c1 = BankCustomer("Visal", "C001", 2000)
c2 = BankCustomer("Bunthoeurn", "C002", 1500)
c3 = BankCustomer("Blue", "C003", 1000)

# Match Expected Output
print("========== BANK CUSTOMER SYSTEM ==========")
print(f"Customer: {c1.get_name()}")
print(f"Customer ID: {c1.get_customer_id()}")
print(f"Initial Balance: {c1.get_balance()}")
print()

c1.deposit(500)
print()
c1.transfer(c2, 300)
print()
print("========== TRANSACTION COMPLETED ==========")

# Test withdrawal and print all customers
print()
c2.withdraw(200)
print()
print(c1)
print()
print(c2)
print()
print(c3)