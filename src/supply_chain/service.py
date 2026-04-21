# Mock data for supply chain
SUPPLY_CHAIN_DATA = [
    {"id": "sc1", "item": "Biomass Feedstock", "quantity": 5000, "unit": "tons", "status": "In Transit"},
    {"id": "sc2", "item": "Bio-ethanol", "quantity": 1200, "unit": "liters", "status": "Stored"}
]

def get_supply_chain_status():
    return SUPPLY_CHAIN_DATA
