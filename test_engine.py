from app.data import initial_state
from app.engine import analyse_connections, propagate_delay, find_alternatives

def test_initial_connection_analysis_is_deterministic():
    state = initial_state()
    results = analyse_connections(state)
    assert len(results) == 3
    assert [item['risk'] for item in results] == ['at_risk', 'safe', 'at_risk']

def test_delay_can_turn_connection_into_missed():
    state = initial_state()
    propagate_delay(state, 'FC101', 25)
    first = next(item for item in analyse_connections(state) if item['id'] == 'CON-001')
    assert first['risk'] == 'missed'
    assert first['available_buffer_min'] == -7

def test_route_search_returns_path():
    routes = find_alternatives(initial_state(), 'CSMT', 'PUNE')
    assert routes
    assert routes[0]['stations'][0] == 'CSMT'
    assert routes[0]['stations'][-1] == 'PUNE'
