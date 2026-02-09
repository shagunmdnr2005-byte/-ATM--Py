class ATM:
    def __init__(self,name,balance = 0):
        self.name = name
        self.balance = balance
    def check_balance(self):
        print(f"Your current balance is: {self.balance}")
    def deposit(self):
        amount = int(input("Enter amount to deposit: "))
        if amount > 0:
            self.balance += amount
            print(f"{amount} deposited successfully.")
        else:
            print("Invalid amount!")
    def withdraw(self):
        amount = int(input("Enter amount to withdraw: "))
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.balance:
            print("Insufficent balance!")
        else:
            self.balance -= amount
            print(f"{amount} withdrawn succesfully.")
    def menu(self):
        while True:
            print("\n------ATM MENU------")
            print("1.Check Balance")
            print("2.Deposit Money")
            print("3.Withdraw Money")
            print("4.Exit")
            choice = input("Enter your choice (1-4):")
            if choice == "1":
                self.check_balance()
            elif choice == "2":
                self.deposit()
            elif choice == "3":
                self.withdraw()
            elif choice == "4":
                print("Thank you for using ATM.Goodbye!")
                break
            else:
                print("Invalid choice! Please try again.")
name = input("Enter your name: ")
atm = ATM(name,1000)
atm.menu()

        
