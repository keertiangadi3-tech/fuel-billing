from fuel import calculate_bill
def test_no_discount():
    total, discount, final = calculate_bill(10, 100)
    assert total == 1000
    assert discount == 0
    assert final == 1000
def test_discount():
    total, discount, final = calculate_bill(25, 100)
    assert total == 2500
    assert discount == 125
    assert final == 2375
def test_exact_2000():
    total, discount, final = calculate_bill(20, 100)
    assert total == 2000
    assert discount == 0
    assert final == 2000