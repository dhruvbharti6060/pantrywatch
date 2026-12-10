from datetime import date
import pantrywatch as p
T = date(2026, 1, 10)
I = [{"name": "milk", "expires": "2026-01-09", "qty": "1"},
     {"name": "rice", "expires": "2026-12-01", "qty": "1"},
     {"name": "curd", "expires": "2026-01-12", "qty": "1"}]
def test_expiring_sorted():
    assert [i["name"] for i in p.expiring(I, 7, T)] == ["milk", "curd"]
def test_labels():
    assert p.label(-1) == "EXPIRED 1d ago" and p.label(0) == "expires TODAY"
