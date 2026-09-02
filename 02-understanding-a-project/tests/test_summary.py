from src.main import calculate_summary

def test_summary():
    res = calculate_summary([1.0, 2.0, 3.0])
    assert res["count"] == 3
    assert res["sum"] == 6.0
    assert res["avg"] == 2.0
