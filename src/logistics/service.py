# Mock data for logistics
LOGISTICS_DATA = [
    {"id": "log1", "route": "Port A to Refinery B", "vessel": "Energy Transporter 1", "eta": "2023-12-01"},
    {"id": "log2", "route": "Refinery B to Distribution Center C", "vessel": "Truck Fleet 5", "eta": "2023-11-25"}
]

def get_logistics_info():
    return LOGISTICS_DATA
