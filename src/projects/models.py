import uuid

class Project:
    def __init__(self, name, description, owner, collaborators=None, energy_type=None, region=None, funding_goal=0, current_funding=0):
        self.id = str(uuid.uuid4())
        self.name = name
        self.description = description
        self.owner = owner
        self.collaborators = collaborators if collaborators is not None else []
        self.energy_type = energy_type or "General"
        self.region = region or "Global"
        self.funding_goal = funding_goal
        self.current_funding = current_funding

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "owner": self.owner,
            "collaborators": self.collaborators,
            "energy_type": self.energy_type,
            "region": self.region,
            "funding_goal": self.funding_goal,
            "current_funding": self.current_funding
        }