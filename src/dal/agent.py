from db.engine import Agent 

class CreateAgent(Agent):
    def __init__(self, name, roll):
        self.name: str = name 
        self.roll: str = roll 



