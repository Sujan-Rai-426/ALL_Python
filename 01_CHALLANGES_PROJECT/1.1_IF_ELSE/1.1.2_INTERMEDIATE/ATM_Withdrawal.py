

#  ATM Withdrawal – Check if balance ≥ amount and amount is multiple of 100.balance = 5000
balance = 5000
amount = int(input("Enter amount to withdraw: "))
if amount > balance:
    print("Insufficient balance")
elif amount % 100 != 0:
    print("Amount must be a multiple of 100")
elif amount <= 0:
    print("Invalid amount")
else:
    balance -= amount
    print("Withdrawn:", amount)
    print("Remaining balance:", balance)
