import pytest
from fm1_controller.core.clock import tick_interval

def test_interval():
    assert tick_interval(120) == pytest.approx(60 / 2880)

def test_invalid_bpm():
    with pytest.raises(ValueError):
        tick_interval(0)
