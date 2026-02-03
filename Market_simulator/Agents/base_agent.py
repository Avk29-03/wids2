from abc import ABC, abstractmethod
class Agent(ABC):
    def __init__(self, agent_id, name):
        self.name = name
        self.agent_id = agent_id
        self.inventory = []
        self.cash = 0
    @abstractmethod
    def get_action(self, observation):
        pass
    
    def reset(self):
        self.inventory = []
        self.cash = 0
    