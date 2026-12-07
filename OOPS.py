class Car:
    def __init__(self, model, brand, fuel_type, price):
        self.model = model
        self.brand = brand
        self.fuel_type = fuel_type
        self.price = price
    def discount(self):
        discount_amount = (self.price * 10) / 100
        final_price = self.price - discount_amount
        return final_price
    def display_info(self):
        print("Car Model:", self.model)
        print("Brand:", self.brand)
        print("Fuel Type:", self.fuel_type)
        print("Original Price: $", self.price)
        print("Discounted Price: $", self.discount())
    def __str__(self):
        return f"{self.brand} {self.model}"
car = Car("Model S", "Tesla", "Electric", 7999)
print(car)
car.display_info()