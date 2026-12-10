from batch_calculator import process_calculation

def test_add_returns_ok_with_sum():
    assert process_calculation("add", "10", "7") == ("OK", 17, "")
