"""Tests for package_dispatch.sort."""

import pytest

from package_dispatch import REJECTED, SPECIAL, STANDARD, sort


def test_standard_small_light():
    assert sort(10, 10, 10, 5) == STANDARD


def test_special_bulky_by_volume_exactly_one_million():
    # 100 * 100 * 100 = 1_000_000
    assert sort(100, 100, 100, 5) == SPECIAL


def test_special_bulky_by_single_dimension_150():
    assert sort(150, 10, 10, 5) == SPECIAL
    assert sort(10, 150, 10, 5) == SPECIAL
    assert sort(10, 10, 150, 5) == SPECIAL


def test_special_heavy_exactly_20_kg():
    assert sort(10, 10, 10, 20) == SPECIAL


def test_special_heavy_above_20():
    assert sort(10, 10, 10, 25) == SPECIAL


def test_rejected_bulky_and_heavy():
    assert sort(150, 10, 10, 20) == REJECTED
    assert sort(100, 100, 100, 20) == REJECTED


def test_volume_just_below_not_bulky_by_volume():
    # 99.99^3 < 1_000_000, no dim >= 150
    assert sort(99.99, 99.99, 99.99, 5) == STANDARD


def test_dimension_just_below_150_not_bulky():
    assert sort(149.99, 10, 10, 5) == STANDARD


def test_mass_just_below_20_not_heavy():
    assert sort(10, 10, 10, 19.99) == STANDARD


def test_invalid_non_positive_dimension():
    with pytest.raises(ValueError, match="width"):
        sort(0, 10, 10, 5)


def test_invalid_non_positive_mass():
    with pytest.raises(ValueError, match="mass"):
        sort(10, 10, 10, 0)


def test_invalid_type():
    with pytest.raises(TypeError):
        sort("10", 10, 10, 5)
