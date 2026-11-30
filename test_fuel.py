from fuel import calculate_fuel_cost
def test_petrol_cost():
    assert calculate_fuel_cost(10, 100) == 1000
def test_diesel_cost():
    assert calculate_fuel_cost(20, 90) == 1800
def test_fuel_cost():
    assert calculate_fuel_cost(5, 100) == 500