class InsufficientAmount(Exception):
    pass

class Wallet:
    def __init__(self, initial_amount = 0):
        self.balance = initial_amount # si précisé à l'initialisation

    def add_cash(self, amount): # méthode pour ajouter de l'argent
        self.balance += amount

    def spend_cash(self, amount): # méthode pour retirer de l'argent
        if self.balance < amount:
            raise InsufficientAmount(f"Not enough to spend {amount}")
        self.balance -= amount
