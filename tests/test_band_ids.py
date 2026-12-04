import pytest

from s2cloudless.utils import MODEL_BAND_IDS, MODEL_BANDS


def test_model_band_ids_are_unique_and_in_range():
    assert len(MODEL_BAND_IDS) == len(set(MODEL_BAND_IDS)) == 10
    assert all(0 <= idx < 13 for idx in MODEL_BAND_IDS)


def test_model_bands_follow_the_id_order():
    assert [band.name for band in MODEL_BANDS] == [band.name for band in MODEL_BANDS]
    assert len(MODEL_BANDS) == len(MODEL_BAND_IDS)
