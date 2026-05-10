import pytest
from decimal import Decimal
from npv_engine import npv, verify_npv, npv_explained


# -------------------------------
# 1. Test du calcul de base
# -------------------------------

def test_npv_basic():
    rate = "0.05"
    cashflows = ["-1000", "300", "400", "500"]

    result = npv(rate, cashflows)

    assert result == Decimal("80.4448763632437101824856927")


# -------------------------------
# 2. Test de cohérence
# -------------------------------

def test_verify_npv():
    rate = "0.05"
    cashflows = ["-1000", "300", "400", "500"]

    result = verify_npv(rate, cashflows)

    assert result > 0


# -------------------------------
# 3. Test du détail
# -------------------------------

def test_npv_explained():
    rate = "0.05"
    cashflows = ["-1000", "300", "400", "500"]

    total, details = npv_explained(rate, cashflows)

    assert len(details) == 4
    assert details[0]["flux"] == Decimal("-1000")
    assert total > 0


# -------------------------------
# 4. Test d'erreur
# -------------------------------

def test_invalid_input():
    rate = "invalid"
    cashflows = ["-1000", "300"]

    with pytest.raises(Exception):
        verify_npv(rate, cashflows)
