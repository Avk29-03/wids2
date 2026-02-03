class Agent:
    def __init__(self, agent_id, name):
        self.name = name
        self.agent_id = agent_id
        self.inventory = []
        self.cash = 0

    def act(self, observation):
        raise NotImplementedError("This method should be overridden by subclasses.")
    
    def reset(self):
        self.inventory = []
        self.cash = 0
    