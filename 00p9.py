
class BankAccount:
    def __init__(self, balance: float = 0):
        self.__balance = balance

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit sum needs to be positive")
        self.__balance += amount

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Take out cash amount needs to be positive")
        if amount > self.__balance:
            raise ValueError("Not enough money")
        self.__balance -= amount

    @property
    def balance(self):
        return self.__balance


class UserProfile:
    def __init__(self, email: str):
        self.email = email

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, value: str):
        if "@" not in value:
            raise ValueError("Email needs to have @")
        self.__email = value


class Battery:
    def __init__(self, charge: int = 100):
        self.charge = charge

    @property
    def charge(self):
        return self.__charge

    @charge.setter
    def charge(self, value: int):
        if value < 0:
            self.__charge = 0
        elif value > 100:
            self.__charge = 100
        else:
            self.__charge = value


class Speaker:
    def __init__(self, volume: int = 5):
        self.volume = volume

    @property
    def volume(self):
        return self.__volume

    @volume.setter
    def volume(self, value: int):
        if value < 0:
            self.__volume = 0
        elif value > 10:
            self.__volume = 10
        else:
            self.__volume = value


class Character:
    def __init__(self, health: int = 100):
        self.__health = min(max(health, 0), 100)

    def damage(self, amount: int):
        self.__health = max(self.__health - amount, 0)

    def heal(self, amount: int):
        self.__health = min(self.__health + amount, 100)

    @property
    def health(self):
        return self.__health


class PasswordManager:
    def __init__(self, password: str):
        if len(password) < 8:
            raise ValueError("Password needs to be at least 8 characters long")
        self.__password = password

    def change_password(self, old: str, new: str):
        if old != self.__password:
            raise ValueError("Invalid old password")
        if len(new) < 8:
            raise ValueError("New password needs to be at least 8 characters long")
        self.__password = new
        return True