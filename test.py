class Player:
    

    def __init__(self, id: int, name: str) -> None:
        self.id = id
        self.name = name
        self.scores = 0
        self.games = []

    def add_result(self, game_id: int, scores: int) -> None:
        self.games.append(game_id)
        self.scores += scores

    def get_mean(self) -> float:
        if not self.games:
            return 0.0
        return self.scores / len(self.games)
    
p = Player(1, 'Bilbo')
print(p.id)              
print(p.name)            
print(p.scores)          
print(p.games)     

p.add_result(15, 10) 
p.add_result(21, 5)  
print(p.scores)          
print(p.games)           
print(p.get_mean())      


class Creature: 
    def __init__(self) -> None:
        self.health_points: int = 0

class EarthCreature(Creature):
    def __init__(self) -> None:
        self.health_points: int = 0
        
class Troll(EarthCreature):
    def __init__(self) -> None: 
        self.health_points: int = 100
        
class Elf(EarthCreature):
    def __init__(self) -> None: 
        self.health_points: int = 80

class SeaCreature(Creature):
    def __init__(self) -> None:
        self.health_points: int = 0
        
class Mermaid(SeaCreature):
    def __init__(self) -> None:
        self.health_points = 60
        
class Siren(SeaCreature):
    def __init__(self) -> None:
        self.health_points = 75

class AirCreature(Creature):
    def __init__(self) -> None: 
        self.health_points = 0

class Dragon(AirCreature):
    def __init__(self) -> None:
        self.health_points = 120
        
class Pegasus(AirCreature):
    def __init__(self) -> None: 
        self.health_points = 85
        