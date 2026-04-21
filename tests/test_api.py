import pytest
from src.api.main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_projects_route(client):
    rv = client.get('/projects')
    assert rv.status_code == 200

def test_supply_chain_route(client):
    rv = client.get('/supply-chain')
    assert rv.status_code == 200
    assert b'Biomass Feedstock' in rv.data

def test_logistics_route(client):
    rv = client.get('/logistics')
    assert rv.status_code == 200
    assert b'Port A to Refinery B' in rv.data

def test_business_dev_route(client):
    rv = client.get('/business-dev')
    assert rv.status_code == 200
    assert b'Wind Farm Expansion' in rv.data
