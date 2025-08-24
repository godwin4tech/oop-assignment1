# Smartphone base class
class Smartphone:
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.battery_life = battery_life  # in hours
    
    def call(self, number):
        return f"{self.brand} {self.model} is calling {number}..."
    
    def battery_status(self):
        return f"Battery life: {self.battery_life} hours remaining"


# Subclass with inheritance (Smartphone → GamingSmartphone)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, battery_life, gpu):
        super().__init__(brand, model, battery_life)
        self.gpu = gpu

    # Method overriding (Polymorphism)
    def battery_status(self):
        return f"{self.brand} {self.model} (Gaming) has {self.battery_life} hours battery with GPU {self.gpu}."


# Create objects
phone1 = Smartphone("Samsung", "S24", 20)
phone2 = GamingSmartphone("Asus", "ROG Phone 7", 15, "Adreno 730")

# Test methods
print(phone1.call("0723456789"))
print(phone1.battery_status())

print(phone2.call("0112233445"))
print(phone2.battery_status())
