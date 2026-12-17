# Python Mission 1: Ride App Fare Meter


# 1. Parent class
class Ride:
    base = 0
    per_km = 0
    total_rides = 0  # class-level counter

    def __init__(self, rider, km):
        self.rider = rider
        self.km = km
        Ride.total_rides += 1  # increase on the class, not on self

    def fare(self):
        return self.base + self.per_km * self.km

    # Bonus: nice output for print(ride)
    def __str__(self):
        return f"{type(self).__name__} | {self.rider} | {self.km} km | Tk {self.fare()}"


# 2. Child classes - only change their own base and per_km
class Bike(Ride):
    base = 20
    per_km = 12


class CNG(Ride):
    base = 30
    per_km = 18


# 3. Car with AC
class Car(Ride):
    base = 60
    per_km = 30
    ac_charge = 50

    def __init__(self, rider, km, ac=False):
        super().__init__(rider, km)
        self.ac = ac

    def fare(self):
        total = super().fare()
        if self.ac:
            total += self.ac_charge
        return total


# Bonus: Truck
class Truck(Ride):
    base = 150
    per_km = 40


# 4. Driver
class Driver:
    def __init__(self, name):
        self.name = name
        self.__balance = 0  # private

    @property
    def balance(self):
        return self.__balance

    def complete(self, ride):
        earning = ride.fare() * 80 / 100
        self.__balance += earning

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be greater than 0")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print(f"Withdrew Tk {amount}. Balance: Tk {self.__balance}")


# 5. Polymorphism - no if-check on the vehicle type inside the loop
def show_fares(rides):
    total = 0
    for ride in rides:
        print(ride)
        total += ride.fare()
    return total


# ========== Tests ==========
milon = Driver("Milon")

rides = [
    Bike("Rafi", 5),
    CNG("Nila", 10),
    Car("Tanvir", 10, ac=True),
    Car("Sumi", 4),
]

total_fare = show_fares(rides)
for ride in rides:
    milon.complete(ride)

commission = total_fare * 20 / 100
print(f"\nTotal fare: Tk {total_fare} | Company commission: Tk {commission} | "
      f"Milon's balance: Tk {milon.balance}")
print(f"Ride.total_rides = {Ride.total_rides}\n")

milon.withdraw(500)   # Balance: Tk 204
milon.withdraw(300)   # Insufficient balance
milon.withdraw(-50)   # Error message

# milon.balance = 5000
# AttributeError: property 'balance' of 'Driver' object has no setter

# ========== Bonus: add Truck, loop code unchanged ==========
print("\n--- With Truck ---")
rides.append(Truck("Karim", 8))
show_fares(rides)