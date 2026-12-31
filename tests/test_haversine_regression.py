import numpy as np
import pytest
from haversine import haversine_vector


def test_nested_tracks_are_not_latitude_longitude_columns():
    track = np.array([[0., 1.], [2., 3.], [4., 5.]])
    for comb in (False, True):
        with pytest.raises(ValueError, match="two-dimensional"):
            haversine_vector(track[None, ...], track[None, ...], comb=comb)
    np.testing.assert_allclose(haversine_vector(track, track), [0, 0, 0])
