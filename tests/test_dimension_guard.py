import numpy as np
import pytest

from s2cloudless.cloud_detector import S2PixelCloudDetector


def test_empty_spatial_dimension_is_rejected():
    data = np.zeros((1, 0, 4, 13), dtype=np.float32)
    with pytest.raises(ValueError, match="empty spatial dimension"):
        S2PixelCloudDetector._check_data_dimension(data, 4)


def test_wrong_dimension_still_reports_the_hint():
    with pytest.raises(ValueError, match="np.newaxis"):
        S2PixelCloudDetector._check_data_dimension(np.zeros((2, 3, 13)), 4)


def test_valid_shape_passes():
    S2PixelCloudDetector._check_data_dimension(np.zeros((1, 2, 2, 13), dtype=np.float32), 4)
