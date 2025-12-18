# tests/test_transformations.py
from src.data_preparation import transform_data

def test_transform_data_basic():
    input_data = {"a": 1, "b": 2}
    out = transform_data(input_data)
    assert "a" in out
    assert isinstance(out["a"], int)

def test_transform_edge_case():
    input_data = {"a": None}
    out = transform_data(input_data)
    assert out.get("a", None) is not None  # None remplacé par 0
