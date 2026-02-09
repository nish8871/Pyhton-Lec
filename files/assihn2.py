class Vehiche:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

    
class car(Vehiche):

    def __init__(self,seat,brand,model):
        super().__init__(brand,model)
        self.seat=seat

    def __str__(self):
        return f" {self.model} {self.brand} {self.seat}"

class bike(Vehiche):

    def __init__(self, brand, model,engine):
        super().__init__(brand, model)
        self.engine=engine

    def __str__(self):
        return f"{self.model} {self.brand} {self.engine}"
    


c1=car(5,'tata',2015)

b1=bike('tvs',2018,'220cc')

print(c1)
print(b1)