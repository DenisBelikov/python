class BankAccount:
    interest_rate = 0.05  # Процентная ставка (атрибут класса)

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner} пополнил счёт на {amount}.\
               Новый баланс: {self.balance}")

    @classmethod
    def set_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate
        print(f"Процентная ставка изменена на {cls.interest_rate}")

    @staticmethod
    def is_valid_amount(amount):
        return amount > 0


# Пример использования
account = BankAccount("Иван", 1000)

# Работа с экземпляром
account.deposit(500)  # Иван пополнил счёт на 500. Новый баланс: 1500

# Работа с классом
BankAccount.set_interest_rate(0.07)  # Процентная ставка изменена на 0.07

# Использование статического метода
print(BankAccount.is_valid_amount(200))  # True
