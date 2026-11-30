class Body:
    def __init__(self, mass, heat_capacity, temperature):
        if mass <= 0:
            raise ValueError("mass has to be bigger than 0")
        if heat_capacity <= 0:
            raise ValueError("heat capacity has to be bigger than 0")
        if temperature < 0:
            raise ValueError("temperature can't be smaller than 0")

        self.mass = mass
        self.heat_capacity = heat_capacity
        self.temperature = temperature

    def add_heat(self, heat):
        delta_temperature = heat/(self.mass*self.heat_capacity)
        new_temperature = delta_temperature + self.temperature    
        self.temperature = new_temperature
        return self.temperature

if __name__ == "__main__":
    body = Body(100,0.15,200)
    heat1 = body.add_heat(20)
    print(heat1)  
    heat2 = body.add_heat(-40)
    print(heat2) 