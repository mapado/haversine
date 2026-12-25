from math import isclose, pi, radians

from haversine import Unit, inverse_haversine, inverse_haversine_vector


def test_inverse_haversine_at_poles():
    distance = radians(90 - 0.0074)
    for sign, bearing in [(1, 0), (-1, pi)]:
        latitude, _ = inverse_haversine(
            (sign * 0.0074, 0), distance, bearing, Unit.RADIANS
        )
        assert isclose(latitude, sign * 90, abs_tol=1e-6)


def test_inverse_haversine_vector_at_poles():
    import pytest
    np = pytest.importorskip("numpy")
    distance = radians(90 - 0.0074)
    latitudes, _ = inverse_haversine_vector(
        [(0.0074, 0), (-0.0074, 0), (10, 0)],
        [distance, distance, 0], [0, pi, 0], Unit.RADIANS
    )
    np.testing.assert_allclose(latitudes, [90, -90, 10], atol=1e-6, rtol=0)
