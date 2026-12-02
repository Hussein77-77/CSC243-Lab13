class Garage:
    def __init__(self, name, cars):
        self.name=str(name)
        self.__cars=int(cars)
        self.__open=False
        self.__moves=0
    def get_cars(self):
        return self.__cars
    def get_moves(self):
        return self.__moves
    def is_open(self):
        if self.__open:
            return True
        else:
            return False
    def open_door(self):
        if self.is_open():
            print("Already open.")
        else:
            self.__open=True
            print("Door open.")
    def close_door(self):
        if not self.is_open():
            print("Already closed.")
        else:
            self.__open=False
            print("Door closed")
    def __str__(self):
        if self.is_open():
            d="open"
        else:
            d="closed"
        return f"Garage{self.name}: {self.get_cars()} cars, {d}"
    def __door_ok(self):
        if self.is_open():
            return True
        else:
            return False
    def __space_ok(self, n):
        total=self.__cars+n
        if total<6:
            return True
        else:
            return False
    def __cars_ok(self, n):
        if n<self.__cars:
            return True
        else:
            return False
    def __ready_in(self, n):
        if self.is_open() and self.__space_ok(n):
            return True
        else:
            return False
    def can_enter(self, n):
        return self.__ready_in(n)
    def enter(self, n):
        if n<=0:
            print("Invalid number.")
        elif not self.is_open():
            print("Door closed.")
        elif not self.__space_ok(n):
            print("Grage full.")
        else:
            self.__moves+=1 
            self.__cars+=n
            print(f"In: {n} car(s)")
    def leave(self, n):
        if n<=0:
            print("Invalid number.")
        elif not self.is_open():
            print("Door closed.")
        elif n>self.__cars:
            print("Not enough cars.")
        else:
            self.__moves+=1 
            self.__cars-=n
            print(f"Out: {n} car(s)")