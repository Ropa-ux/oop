# Define a base class called 'Car'
class Car:
    # Constructor method to initialize object attributes
    def __init__(self, brand, model):
        self.brand = brand        # Public attribute
        self.model = model        # Public attribute
        self.__mileage = 0        # Private attribute (encapsulated)

    # Method to display car details
    def display_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}")

    # Getter method to access private mileage
    def get_mileage(self):
        return self.__mileage

    # Setter method to safely update private mileage
    def update_mileage(self, miles):
        if miles >= 0:
            self.__mileage += miles
        else:
            print("Mileage cannot be negative.")

# Create an object (instance) of Car
my_car = Car("Toyota", "Corolla")
my_car.display_info()                  # Call method to display info
my_car.update_mileage(100)            # Update mileage
print(my_car.get_mileage())           # Access mileage using getter


# Define a subclass (child class) that inherits from Car
class ElectricCar(Car):
    # Constructor method for ElectricCar
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)     # Call the constructor of the parent class
        self.battery_size = battery_size   # New attribute specific to ElectricCar

    # Method overriding (polymorphism)
    def display_info(self):
        print(f"{self.brand} {self.model} with {self.battery_size} kWh battery")


# Create an object of the ElectricCar class
my_electric_car = ElectricCar("Tesla", "Model 3", 75)
my_electric_car.display_info()  # Calls the overridden method from ElectricCar
# object oriented programming
