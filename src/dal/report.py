from db.engine import Reports 


class CreateReport(Reports):
    def __init__(self, agent_id, terrorist_id, information):
        self.agent_id = agent_id
        self.terrorist_id = terrorist_id
        self.information = information 
    
        


