# from abc import ABC,abstractmethod
# class Myclass(ABC):
#     @abstractmethod
#     def m1(self):
#         pass

# from abc import ABC,abstractmethod
# class Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass
# class Car(Vehicle):
#     def start(self):
#         print("Car starts with key")
# class Scooty(Vehicle):
#     def start(self):
#         print("Scooty starts with button")

# c=Car()
# c.start()
# s=Scooty()
# s.start()

# from abc import ABC,abstractmethod
# class Payment(ABC):
#     @abstractmethod
#     def pay(self):
#         pass
# class Upi(Payment):
#     def pay(self,amount):
#         print(amount,"Rupees Paid through UPI successfully")
# class Credit(Payment):
#     def pay(self,amount):
#         amount=amount-100
#         print(amount,"is paid after offer through credit card")
# class COD(Payment):
#     def pay(self,amount):
#         amount=amount+50
#         print(amount,"is paid through net cash")



# from abc import ABC,abstractmethod
# class Employee(ABC):
#     @abstractmethod
#     def salary(self):
#         pass
# class FullTimeEmployee(Employee):
#     def __init__(self,months,sal):
#         self.total=months*sal
#     def salary(self):
#         print("Total Salary = ",self.total)
# class Freelancer(Employee):
#     def __init__(self,time,sal):
#         self.total=time*sal
#     def salary(self):
#         print("Total Salary = ",self.total)   
# class ParttimeEmployee(Employee):
#     def __init__(self,projects,sal):
#         self.total=projects*sal
#     def salary(self):
#         print("Total Salary = ",self.total)

# f=FullTimeEmployee(12,30000)
# print("FullTime Job Employee")
# f.salary()

# fr=Freelancer(100,500)
# print("Freelancer ")
# fr.salary()

# p=ParttimeEmployee(5,10000)
# print("PartTime Job Employee")
# p.salary()



# from abc import ABC, abstractmethod
# class FoodDelivery(ABC):
#     @abstractmethod
#     def order(self):
#         pass

# class RestaurantOrder(FoodDelivery):
#     def __init__(self, item, quantity, price):
#         self.item = item
#         self.quantity = quantity
#         self.price = price

#     def order(self):
#         total = self.quantity * self.price
#         print("Restaurant Order")
#         print("Food Item : ", self.item)
#         print("Quantity : ", self.quantity)
#         print("Total Amount : ", total)

# class GroceryOrder(FoodDelivery):
#     def __init__(self, item, quantity, price):
#         self.item = item
#         self.quantity = quantity
#         self.price = price

#     def order(self):
#         total = self.quantity * self.price
#         print("Grocery Order")
#         print("Grocery Item : ", self.item)
#         print("Quantity : ", self.quantity)
#         print("Total Amount : ", total)

# class DeliveryOrder(FoodDelivery):
#      def __init__(self, distance, charge):
#         self.distance = distance
#         self.charge = charge

#      def order(self):
#         total = self.distance * self.charge
#         print("Delivery Order")
#         print("Distance : ", self.distance, "km")
#         print("Delivery Charge : ", total)

# r = RestaurantOrder("Biryani", 2, 250)
# r.order()

# g = GroceryOrder("Rice Bag", 2, 600)
# g.order()

# d = DeliveryOrder(8, 20)
# d.order()


# from abc import ABC, abstractmethod
# class SmartDevice(ABC):
#     @abstractmethod
#     def operate(self):
#         pass

# class SmartLight(SmartDevice):
#     def __init__(self, room, brightness):
#         self.room = room
#         self.brightness = brightness

#     def operate(self):
#         print("Smart Light")
#         print("Room : ", self.room)
#         print("Brightness : ", self.brightness, "%")
#         print("Light turned ON")

# class SmartAC(SmartDevice):
#     def __init__(self, room, temperature):
#         self.room = room
#         self.temperature = temperature

#     def operate(self):
#         print("Smart AC")
#         print("Room : ", self.room)
#         print("Temperature : ", self.temperature)
#         print("AC turned ON")

# class SmartDoor(SmartDevice):
#     def __init__(self, door, status):
#         self.door = door
#         self.status = status

#     def operate(self):
#         print("Smart Door")
#         print("Door : ", self.door)
#         print("Status : ", self.status)
#         print("Door operated successfully")

# l = SmartLight("Bedroom", 80)
# l.operate()

# a = SmartAC("Living Room", 24)
# a.operate()

# d = SmartDoor("Main Door", "Locked")
# d.operate()