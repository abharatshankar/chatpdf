class BankAccount:
    def __init__(self,balance):
        self.__balance = balance
    def deposit(self, amount):
        self.__balance = amount + self.__balance

    def withdraw(self):
        self.__balance = self.__balance - 10
    
    def getbalance(self):
        return self.__balance
    
    class Auditor:
        def showBalance(self,bankAccountInstance):
            print(f"{bankAccountInstance.getbalance()}")
            
        
account = BankAccount(5000)
account.deposit(100)
auditorIstance = account.Auditor()
auditorIstance.showBalance(account)