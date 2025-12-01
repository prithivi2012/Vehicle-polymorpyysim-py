from abc import ABC, abstractmethod
class vehicle(ABC):
    def mileage(self,speed):
        pass
class BMW(vehicle):
    def mileage(self,speed):
        print("Mileage of my BMW is: ",speed)
class Ferrari(vehicle):
    def mileage(self,speed):
        print("Mileage of my Ferrari is: ",speed)
r=BMW()
r.mileage(27)
k=Ferrari()
k.mileage(23)

