import pytest
from src.analysis.eoQ import compute_eoq, reorder_point
def test_eoq():
    Q = compute_eoq(1200,50,2)
    assert round(Q,0)==245
def test_rpoint():
    R = reorder_point(7,2,10)
    assert R>0