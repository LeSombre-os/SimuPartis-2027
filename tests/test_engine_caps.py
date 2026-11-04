import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from engine.measure_caps import clamp_direct_adjustment


def test_gini_bounds():
    assert clamp_direct_adjustment("gini", 1.0, "set") == 0.6
    assert clamp_direct_adjustment("gini", 0.1, "set") == 0.2
    assert clamp_direct_adjustment("gini", 5.0, "add") == 0.01
    assert clamp_direct_adjustment("gini", -5.0, "add") == -0.01


def test_co2_bounds():
    assert clamp_direct_adjustment("co2", 1000, "set") == 700
    assert clamp_direct_adjustment("co2", 50, "set") == 100
    assert clamp_direct_adjustment("co2", 10, "pct") == 0.02
    assert clamp_direct_adjustment("co2", -10, "pct") == -0.05


def test_inflation_bounds():
    assert clamp_direct_adjustment("inflation", 100, "set") == 0.06
    assert clamp_direct_adjustment("inflation", -5, "set") == -0.01
    assert clamp_direct_adjustment("inflation", 10, "add") == 0.02
    assert clamp_direct_adjustment("inflation", -10, "add") == -0.02


def test_deficit_bounds():
    assert clamp_direct_adjustment("deficit", 5.0, "add") == 1.5
    assert clamp_direct_adjustment("deficit", -5.0, "add") == -1.5
    assert clamp_direct_adjustment("deficit_public", 5.0, "add") == 1.5


def test_chomage_bounds():
    assert clamp_direct_adjustment("chomage", 100.0, "set") == 20.0
    assert clamp_direct_adjustment("chomage", 0.0, "set") == 3.0
    assert clamp_direct_adjustment("chomage", 10.0, "add") == 3.0
    assert clamp_direct_adjustment("chomage", -10.0, "add") == -3.0
