class Player:
    player_count=0

    def __init__(self,name,level):
        self.name=name
        self.level=level
        Player.player_count+=1
        
    
    def __str__(self):
        return f"{self.name} and {self.level} : player number:{Player.player_count}"
    
p1= Player("nish",1)
p2=Player("anil",2)


print(p1)
print(p2)