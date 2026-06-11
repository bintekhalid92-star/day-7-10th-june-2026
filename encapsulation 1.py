class Mobile:
    def __init__(self):
        self.__battery = 0
       
    def set_battery(self,battery):
        if battery > 0:
            self.__battery = battery
            print(f"battery is {self.__battery} % ")
        else :
            print ("battery is dead")
    
    def get_battery(self):
        return self.__battery
    
mobile = Mobile()
mobile.set_battery(56)

print(mobile.get_battery())